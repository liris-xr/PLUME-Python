"""PLUME records, the entry point of PLUME-Python."""

from __future__ import annotations

import copy
import fnmatch
import functools
import math
import os
from collections.abc import Callable, Hashable, Iterable, Iterator
from functools import cached_property
from uuid import UUID
from warnings import warn

import numpy as np
import pandas as pd
from google.protobuf.message import DecodeError, Message

from plume.decoder.declarations import (
    IDENTIFIER_TYPES,
    Declarations,
    Identifier,
)
from plume.decoder.frame.frame_decoder import FrameDecoder
from plume.decoder.frame.generic import (
    Kind,
    classify,
    merge,
    state_key,
    type_name_of,
)
from plume.decoder.input_action_decoder import read_input_actions
from plume.decoder.lsl_stream_decoder import (
    clock_offsets,
    offset_at,
    read_lsl_samples,
    stream_info,
)
from plume.decoder.record_metadata_decoder import (
    decode_record_metadata,
    decode_record_metrics,
    last_keyframe,
)
from plume.decoder.sample_stream_reader import (
    SampleStreamReader,
    all_message_types,
)
from plume.decoder.transform_tracks import (
    NEVER_NS,
    TransformTracks,
    read_transform_tracks,
)
from plume.decoder.values import enum_name, flatten
from plume.export.xdf_writer import MARKERS_STREAM_XML_HEADER, XDFWriter
from plume.objects import (
    NS_PER_S,
    TRAJECTORY_COLUMNS,
    Object,
    select,
    select_one,
)
from plume.proxy.collection import to_uuid
from plume.proxy.record_metadata import RecordMetadata
from plume.proxy.unity.frame import Frame
from plume.sample.common.marker_pb2 import Marker
from plume.sample.lsl.lsl_stream_pb2 import StreamClockOffset, StreamOpen
from plume.sample.record_pb2 import Keyframe, RecordMetrics
from plume.sample.record_pb2 import RecordMetadata as RecordMetadataSample
from plume.sample.unity.frame_pb2 import Frame as FrameSample
from plume.sample.unity.game_object_pb2 import GameObjectDestroy
from plume.sample.unity.input_action_pb2 import InputActionControls
from plume.sample.unity.input_device_pb2 import (
    HapticImpulse,
    InputDevice,
    InputDeviceTrackingState,
)
from plume.sample.unity.screen_pb2 import ScreenUpdate
from plume.sample.unity.session_pb2 import (
    FrameStats,
    XRPerformanceNotification,
)
from plume.sample.unity.settings.audio_settings_pb2 import AudioSettingsUpdate
from plume.sample.unity.settings.input_system_settings_pb2 import (
    InputSystemSettingsUpdate,
)
from plume.sample.unity.settings.quality_settings_pb2 import (
    QualitySettingsUpdate,
)
from plume.sample.unity.settings.xr_settings_pb2 import XRSettingsUpdate
from plume.sample.unity.time_pb2 import TimeUpdate
from plume.sample.unity.xritk.xritk_interaction_pb2 import (
    XRITKInteraction,
    XRITKInteractionType,
)

# A time in seconds since the start of the record, or a marker label.
Time = float | str


def load(path: str | os.PathLike) -> Record:
    """Opens a PLUME record and reads its game objects and their transforms.

    This one pass over the file takes seconds for large records, and makes
    objects(), object() and trajectories fast. The other data is read when
    requested.
    """
    record = Record(os.fspath(path))
    record._file.tracks
    return record


class Record:
    """A PLUME record.

    Times are in seconds since the start of the record. Wherever a time is
    expected, the label of a marker can be given for the time of its first
    occurrence.

    load() reads the game objects; each other method reads what it needs
    from the file when it is called: keep the results used several times.
    """

    def __init__(self, path: str):
        self.path = path
        self._file = _RecordFile(path)
        self._start = 0.0
        self._end = math.inf

    def __repr__(self) -> str:
        return f"Record({self.path!r}, start={self._start}, end={self._end})"

    @property
    def metadata(self) -> RecordMetadata:
        return self._file.metadata

    @cached_property
    def duration(self) -> float:
        """The duration of the record, or of its time window, in seconds."""
        metrics = self._file.metrics
        if metrics is not None and metrics.duration:
            last_ns = metrics.duration
        else:
            with self._open() as reader:
                last_ns = max(reader.timestamps(), default=0)
        return min(self._end, last_ns / NS_PER_S) - self._start

    def setup(self) -> dict[str, dict]:
        """The setup of the experiment when the time window starts.

        Returns:
            By section, the recorded fields as states() gives them:
            "ApplicationInfo" (product name and version, Unity version,
            platform, scripting backend) and "SystemInfo" (operating system,
            device model, processor, memory, graphics device), then the
            settings in effect at the start of the window, those of the first
            frame from it for "Time" (time scale, fixed time step, target
            frame rate): "Screen" (display resolution, refresh rate, full
            screen mode, window size), "QualitySettings" (level, render
            pipeline asset, vertical sync), "AudioSettings" (sample rate,
            buffer size, speaker mode, spatializer...), "InputSystemSettings"
            (update mode, background behavior, polling frequency) and, while
            XR runs, "XRSettings" (loader, display, eye textures, stereo mode,
            tracking origin, OpenXR runtime, play area boundary points). Their
            changes are given by states(), e.g. states("Screen").
        """
        start_ns = _to_ns(self._start)
        # Strictly before: a keyframe records the settings just after itself.
        keyframe = self._last_keyframe(start_ns - 1) if start_ns > 0 else None
        sections = {}
        states: dict[type[Message], Message] = {}
        with self._open(keyframe) as reader:
            for time_ns, sample in reader.samples(
                RecordMetadataSample, FrameSample, *_SETUP_SAMPLE_TYPES
            ):
                if isinstance(sample, RecordMetadataSample):
                    for info in (sample.application, sample.system):
                        sections[type_name_of(info.DESCRIPTOR)] = flatten(
                            info, reader.declarations
                        )
                    continue
                if isinstance(sample, FrameSample):
                    updates = [
                        TimeUpdate.FromString(data.value)
                        for data in sample.data
                        if data.Is(TimeUpdate.DESCRIPTOR)
                    ]
                elif time_ns <= start_ns:
                    updates = [sample]
                else:
                    continue
                for update in updates:
                    states[type(update)] = merge(
                        states.get(type(update)), update
                    )
                if isinstance(sample, FrameSample) and time_ns >= start_ns:
                    break
            declarations = reader.declarations
        for state in states.values():
            # XR stopped: its last update is empty.
            if state != type(state)():
                sections[type_name_of(state.DESCRIPTOR)] = _fields(
                    state, declarations
                )
        time = sections.get("Time", {})
        # The steps of the frames are no setting.
        time.pop("delta_times", None)
        time.pop("unscaled_delta_times", None)
        return sections

    def between(
        self, start: Time | None = None, end: Time | None = None
    ) -> Record:
        """The part of the record between two times, both included: a record
        whose methods only give the data of that time window."""
        window = copy.copy(self)
        for cached in ("duration", "_objects"):
            window.__dict__.pop(cached, None)
        if start is not None:
            window._start = max(self._start, self._time(start))
        if end is not None:
            window._end = min(self._end, self._time(end))
        return window

    def objects(
        self,
        query: str | UUID | None = None,
        *,
        tag: str | None = None,
        component: str | None = None,
    ) -> list[Object]:
        """The game objects existing in the time window of the record that
        match every given criterion, in creation order.

        Args:
            query: A guid, or a name or path, with * and ? wildcards within
                names and ** for any number of names in a path: "Head" (any
                object named Head), "Player/Head" (a Head whose parent is
                named Player), "/XR Origin/**/Head" (a Head under the root XR
                Origin).
            tag: The tag of the objects.
            component: The type name of one of their components, e.g.
                "Light".
        """
        existing = [
            o
            for o in self._objects
            if o.created <= self._end
            and (o.destroyed is None or o.destroyed > self._start)
        ]
        return [
            o
            for o in select(existing, query, tag=tag)
            if component is None or component in o.components
        ]

    def object(self, query: str | UUID) -> Object:
        """The only game object matching a query (see objects()).

        Raises:
            ObjectNotFound: If no object matches, with the closest names.
            AmbiguousObject: If several objects match, with their paths.
        """
        return select_one(self.objects(), query, _describe)

    def guid(self, identifier: Identifier) -> UUID | None:
        """The guid of what an identifier of a sample identifies.

        Samples refer to game objects, components and assets by an id of the
        record, e.g. in the messages of state() and events().

        Returns:
            The null guid for id 0 (none), None for an id never declared.
        """
        return self._file.declarations.guid(identifier)

    def at(
        self, time: Time | None = None, *, frame: int | None = None
    ) -> Frame:
        """The state of the scenes after the last frame at or before a time,
        or a frame number.

        The state is decoded from the last keyframe before the target, a few
        seconds of frames at most.

        Raises:
            ValueError: If not exactly one of time and frame is given, or if
                there is no frame at or before the target.
        """
        if (time is None) == (frame is None):
            raise ValueError("Expected either a time or a frame number.")

        time_ns = None if time is None else _to_ns(self._time(time))
        with self._open(self._last_keyframe(time_ns, frame)) as reader:
            state = FrameDecoder(reader).decode_until(time_ns, frame)
        if state is None:
            target = time if frame is None else f"frame {frame}"
            raise ValueError(f"No frame at or before {target}.")
        return state

    def frames(
        self, start: Time | None = None, end: Time | None = None
    ) -> Iterator[Frame]:
        """The state of the scenes after each frame between two times.

        A single frame object is updated at each step: use at() to keep the
        state at a time.
        """
        start_ns = _to_ns(max(self._start, self._time(start or 0.0)))
        end_s = self._end if end is None else min(self._end, self._time(end))
        keyframe = self._last_keyframe(start_ns) if start_ns > 0 else None
        with self._open(keyframe) as reader:
            frames = FrameDecoder(reader)
            if start_ns > 0:
                frames.decode_until(time_ns=start_ns - 1)
            for frame in frames:
                if frame.time > end_s:
                    return
                yield frame

    def markers(self) -> pd.DataFrame:
        """The markers: columns time and label."""
        rows = [
            {"time": time_ns / NS_PER_S, "label": marker.label}
            for time_ns, marker in self._file.sparse_samples[Marker]
            if time_ns is not None and self._contains(time_ns)
        ]
        return pd.DataFrame(rows, columns=["time", "label"])

    def inputs(self, action: str | None = None) -> pd.DataFrame:
        """The input actions, all or those whose name matches a glob pattern.

        Columns: time, action ("Map/Action"), type (value, button,
        passthrough), phase (started, performed, canceled), value, press_point
        (for buttons), device_update_age and binding_paths. A raw value (e.g.
        an XR pose) is a dict of its fields. device_update_age is how long
        before the time the device that the value is read from was updated,
        in seconds: not 0 when another device triggers the action, e.g. a
        fallback composite reporting the eye gaze again as the head updates.
        """
        with self._open() as reader:
            rows = [
                {
                    "time": row.pop("time_ns") / NS_PER_S,
                    "device_update_age": row.pop("device_update_age_ns")
                    / NS_PER_S,
                    **row,
                }
                for row in read_input_actions(reader)
                if self._contains(row["time_ns"])
                and (action is None or fnmatch.fnmatch(row["action"], action))
            ]
        columns = ["time", "action", "type", "phase", "value", "press_point"]
        return pd.DataFrame(
            rows, columns=[*columns, "device_update_age", "binding_paths"]
        )

    def devices(self) -> pd.DataFrame:
        """The input devices connected in the time window: one row per
        connection.

        Columns: id (the InputDevice.id that bound_controls() and tracking()
        refer to, new for a reconnected device), connected and disconnected
        (times, NaN if connected until the end), then the device's
        fields as last recorded while connected: layout, base_layouts,
        native (reported by the runtime rather than created by a script),
        interface_name, product, manufacturer, version, usages and
        xr_characteristics.
        """
        rows = []
        connected: dict[int, dict] = {}
        with self._open() as reader:
            for time_ns, device in reader.samples(InputDevice):
                time = time_ns / NS_PER_S
                row = connected.get(device.id)
                if not device.connected:
                    if row is not None:
                        row["disconnected"] = time
                        del connected[device.id]
                    continue
                if row is None:
                    row = {"id": device.id, "connected": time}
                    row.update(disconnected=None)
                    rows.append(row)
                    connected[device.id] = row
                fields = flatten(device, reader.declarations)
                del fields["id"], fields["connected"]
                row.update(fields)
        rows = [
            row
            for row in rows
            if row["connected"] <= self._end
            and (
                row["disconnected"] is None
                or row["disconnected"] > self._start
            )
        ]
        return pd.DataFrame(
            rows, columns=None if rows else ["id", "connected", "disconnected"]
        )

    def bound_controls(self, action: str | None = None) -> pd.DataFrame:
        """The controls that the input actions are bound to, all or those
        whose name matches a glob pattern: one row per change, the controls
        before the time window given at its start.

        Columns: time, action and controls, a list of dicts with the path of
        the control, binding_index (in the action's binding_paths, see
        inputs()), part (of a composite, e.g. "first"), device (id, see
        devices()) and space ("tracking" for a pose of the XR runtime,
        "unknown" otherwise).
        """
        rows = [
            {"time": time, **flatten(sample, Declarations())}
            for time, sample in self._changes(InputActionControls, "action")
            if action is None or fnmatch.fnmatch(sample.action, action)
        ]
        return pd.DataFrame(rows, columns=["time", "action", "controls"])

    def tracking(self) -> pd.DataFrame:
        """Whether the XR runtime tracks the pose of its devices (e.g. the
        eye gaze, the HMD): one row per change, the states before the time
        window given at its start. An untracked pose's value is undefined.

        Columns: time, device (id, see devices()), position and rotation.
        """
        rows = [
            {"time": time, **flatten(sample, Declarations())}
            for time, sample in self._changes(
                InputDeviceTrackingState, "device"
            )
        ]
        return pd.DataFrame(
            rows, columns=["time", "device", "position", "rotation"]
        )

    def interactions(self) -> pd.DataFrame:
        """The XR Interaction Toolkit interactions: columns time, type (e.g.
        select_enter), interactor and interactable (component guids)."""
        rows = [
            {
                "time": time_ns / NS_PER_S,
                "type": enum_name(XRITKInteractionType.DESCRIPTOR, data.type),
                "interactor": declarations.guid(data.interactor),
                "interactable": declarations.guid(data.interactable),
            }
            for time_ns, data, declarations in self._read(XRITKInteraction)
        ]
        columns = ["time", "type", "interactor", "interactable"]
        return pd.DataFrame(rows, columns=columns)

    def states(
        self,
        type_name: str,
        objects: str | UUID | Object | Iterable[Object] | None = None,
    ) -> pd.DataFrame:
        """The states of a recorded type over time: one row per change, with
        the full state after it.

        In a time window, the states set before its start are given at its
        start.

        Args:
            type_name: The type of a component ("Light", "Camera"), an asset
                ("Material") or of the scenes ("RenderSettings", "Time").
            objects: For a component type, the objects of the components, or
                a query selecting them (see objects()).

        Returns:
            Columns time, then object (path), guid (of the object) and
            component (guid) for a component type, or guid for an asset
            type, then the recorded fields, nested ones as "color.r".

        Raises:
            ValueError: If no type has this name.
        """
        message_type = _lookup(_state_types(), type_name)
        kind = classify(message_type.DESCRIPTOR)
        guids = None if objects is None else self._guids(objects)
        destroys = _destroy_types(kind)
        # The states set before the window, by key.
        at_start: dict[Hashable, tuple[dict, Message]] = {}
        rows = []
        with self._open() as reader:
            changes = _state_changes(
                reader.items(message_type, *destroys),
                destroys,
                functools.partial(
                    self._ids, kind, declarations=reader.declarations
                ),
                reader.declarations,
                guids,
            )
            for time_ns, key, ids, state in changes:
                time = (time_ns or 0) / NS_PER_S
                if time > self._end:
                    break
                if time >= self._start:
                    if state is not None:
                        rows.append((time, ids, state))
                elif state is None:
                    at_start.pop(key, None)
                else:
                    at_start[key] = ids, state
        rows = [(self._start, *v) for v in at_start.values()] + rows
        return pd.DataFrame(
            [
                {"time": t, **ids, **_fields(s, reader.declarations)}
                for t, ids, s in rows
            ],
            columns=None if rows else ["time", *_ID_COLUMNS[kind]],
        )

    def events(self, type_name: str | None = None) -> pd.DataFrame:
        """The events of the components and of the session, all or of one
        type (e.g. "ButtonClick", "AudioSourceEvent", "FrameStats").

        The session events are the frame timings of each second
        ("FrameStats"), the performance warnings of the XR runtime
        ("XRPerformanceNotification") and the haptic impulses sent to the
        input devices ("HapticImpulse").

        Returns:
            Columns time, type, object (path), guid (of the object) and
            component (guid), empty for a session event, then the recorded
            fields of the events.

        Raises:
            ValueError: If no event type has this name.
        """
        types = _event_types()
        if type_name is not None:
            types = {type_name: _lookup(types, type_name)}
        rows = [
            {
                "time": time_ns / NS_PER_S,
                "type": type_name_of(event.DESCRIPTOR),
                **ids,
                **_fields(event, declarations),
            }
            for time_ns, event, declarations in self._read(*types.values())
            if (
                ids := self._ids(
                    classify(event.DESCRIPTOR), event, declarations
                )
            )
            is not None
        ]
        columns = ["time", "type", *_ID_COLUMNS[Kind.COMPONENT_EVENT]]
        return pd.DataFrame(rows, columns=None if rows else columns)

    def streams(self) -> pd.DataFrame:
        """The LSL streams: one row per stream, with its stream_id and the
        info of its XML header (name, type, channel_count, nominal_srate,
        channel_format...)."""
        rows = [
            {"stream_id": sample.stream_id, **stream_info(sample.xml_header)}
            for _, sample in self._file.sparse_samples[StreamOpen]
        ]
        return pd.DataFrame(rows)

    def signal(self, stream: str) -> pd.DataFrame:
        """The samples of an LSL stream, given by its name or id: one column
        per channel, indexed by time.

        Raises:
            LookupError: If no stream or several streams have this name.
        """
        streams = self.streams()
        names = streams.get("name", pd.Series(dtype=object))
        matches = streams[(streams.stream_id == stream) | (names == stream)]
        if len(matches) != 1:
            raise LookupError(
                f"{len(matches)} streams named {stream!r}, among "
                f"{sorted(names.dropna())}."
            )

        stream_id = matches.stream_id.iloc[0]
        return self._signals([stream_id])[stream_id]

    def samples(
        self, *message_types: type[Message]
    ) -> Iterator[tuple[float | None, Message]]:
        """The recorded samples of the given types (all if none), as raw
        protobuf messages with their time, None for timeless samples.

        Timeless samples are repeated at the start of each record segment,
        and read once. A sample of an unknown type is read as a
        google.protobuf.Any.
        """
        with self._open() as reader:
            for time_ns, sample in reader.samples(*message_types):
                if time_ns is None:
                    yield None, sample
                elif self._contains(time_ns):
                    yield time_ns / NS_PER_S, sample

    def export_xdf(self, path: str, include_markers: bool = True):
        """Writes the LSL streams, and the markers as a stream, to an XDF
        file.

        As LabRecorder does, the timestamps of a stream whose clock offsets
        were recorded are written in the stream's own clock, with its clock
        offsets: an XDF reader (e.g. pyxdf with synchronize_clocks) maps them
        back to the record's clock.
        """
        offsets_by_stream = clock_offsets(
            self._file.sparse_samples[StreamClockOffset]
        )
        with XDFWriter(path, self.metadata.start_time) as writer:
            if include_markers:
                markers = writer.create_stream(MARKERS_STREAM_XML_HEADER)
                for time, label in self.markers().itertuples(index=False):
                    writer.write_stream_sample(markers, label, time)

            xdf_streams = {}
            with self._open() as reader:
                for time_ns, stream, header, values in read_lsl_samples(
                    reader
                ):
                    if not self._contains(time_ns):
                        continue
                    offsets = offsets_by_stream.get(stream, [])
                    if stream not in xdf_streams:
                        xdf_streams[stream] = writer.create_stream(header)
                        for offset_ns, offset in offsets:
                            writer.write_clock_offset(
                                xdf_streams[stream],
                                offset_ns / NS_PER_S - offset,
                                offset,
                            )
                    time = time_ns / NS_PER_S
                    if offsets:
                        time -= offset_at(offsets, time_ns)
                    writer.write_stream_sample(
                        xdf_streams[stream], values, time
                    )

    def export_csv(self, folder: str | os.PathLike):
        """Writes the tables of the record as CSV files in a folder.

        The folder gets objects.csv (components separated by ";"),
        trajectories.csv (the world pose of each object, at each change),
        markers.csv, inputs.csv, interactions.csv, events.csv, streams.csv
        and stream_<i>.csv for the signal of the i-th stream. The states of a
        type are written with states(type_name).to_csv(path).
        """
        os.makedirs(folder, exist_ok=True)
        objects = self.objects()
        trajectories = []
        for o in objects:
            trajectory = o.trajectory()
            changed = trajectory.ne(trajectory.shift()).any(axis=1)
            trajectories.append(trajectory[changed].assign(guid=o.guid))
        columns = ["time", "guid", *TRAJECTORY_COLUMNS]
        streams = self.streams()
        tables = {
            "objects": pd.DataFrame(
                [
                    (o.guid, o.name, o.path, o.tag, o.layer)
                    + (";".join(o.components), o.created, o.destroyed)
                    for o in objects
                ],
                columns=["guid", "name", "path", "tag", "layer"]
                + ["components", "created", "destroyed"],
            ),
            "trajectories": pd.concat(trajectories).reset_index()[columns]
            if trajectories
            else pd.DataFrame(columns=columns),
            "markers": self.markers(),
            "inputs": self.inputs(),
            "interactions": self.interactions(),
            "events": self.events(),
            "streams": streams,
        }
        for name, table in tables.items():
            table.to_csv(os.path.join(folder, f"{name}.csv"), index=False)
        stream_ids = list(streams.get("stream_id", []))
        signals = self._signals(stream_ids)
        for i, stream_id in enumerate(stream_ids):
            path = os.path.join(folder, f"stream_{i}.csv")
            signals[stream_id].to_csv(path)

    @property
    def _tracks(self) -> TransformTracks:
        return self._file.tracks

    @cached_property
    def _objects(self) -> list[Object]:
        """The game objects of the record, in creation order."""
        tracks = self._tracks
        return [
            Object(
                guid=tracks.game_object_guids[i],
                name=tracks.names[i],
                path=tracks.paths[i],
                tag=tracks.tags[i],
                layer=tracks.layers[i],
                components=tracks.components[i],
                created=tracks.created_ns[i] / NS_PER_S,
                destroyed=(
                    None
                    if tracks.destroyed_ns[i] == NEVER_NS
                    else tracks.destroyed_ns[i] / NS_PER_S
                ),
                _record=self,
                _transform=int(i),
            )
            for i in np.argsort(tracks.created_ns, kind="stable")
            if tracks.created_ns[i] != NEVER_NS
        ]

    def _guids(self, objects) -> set:
        if isinstance(objects, (str, UUID)):
            objects = self.objects(objects)
        elif isinstance(objects, Object):
            objects = [objects]
        return {o.guid for o in objects}

    def _ids(
        self, kind: Kind, message: Message, declarations: Declarations
    ) -> dict | None:
        """The columns identifying what a message is about, or None for an
        undeclared component."""
        if kind is Kind.ASSET_UPDATE:
            return {"guid": declarations.guid(message.ListFields()[0][1])}
        if kind is Kind.GLOBAL:
            return {}
        component = declarations.get(message.component)
        if component is None:
            warn("Samples refer to undeclared components: skipped.")
            return None
        guid = declarations.guid(component.game_object)
        return {
            "object": self._file.paths.get(guid),
            "guid": guid,
            "component": to_uuid(component.guid),
        }

    def _changes(
        self, message_type: type[Message], key: str
    ) -> list[tuple[float, Message]]:
        """The samples of a type in the time window that change the state of
        their key (a field), after those in effect at its start."""
        recorded = {}
        at_start = {}
        changes = []
        with self._open() as reader:
            for time_ns, sample in reader.samples(message_type):
                time = time_ns / NS_PER_S
                if time > self._end:
                    break
                value = getattr(sample, key)
                # Recorded again by a keyframe: no change.
                if recorded.get(value) == sample:
                    continue
                recorded[value] = sample
                if time < self._start:
                    at_start[value] = sample
                else:
                    changes.append((time, sample))
        return [(self._start, s) for s in at_start.values()] + changes

    def _window_ns(self) -> tuple[int, float]:
        return _to_ns(self._start), self._end * NS_PER_S

    def _time(self, time: Time) -> float:
        """Returns a time in seconds, given as such or by a marker label."""
        if not isinstance(time, str):
            return float(time)
        marker_times = self._file.marker_times
        if time not in marker_times:
            raise ValueError(
                f"No marker {time!r}, among {sorted(marker_times)}."
            )
        return marker_times[time]

    def _contains(self, time_ns: int) -> bool:
        return self._start <= time_ns / NS_PER_S <= self._end

    def _signals(self, stream_ids: Iterable[str]) -> dict[str, pd.DataFrame]:
        """The signals of LSL streams (see signal()), read in one pass."""
        samples = {stream_id: ([], []) for stream_id in stream_ids}
        with self._open() as reader:
            for time_ns, stream_id, _, values in read_lsl_samples(reader):
                if stream_id in samples and self._contains(time_ns):
                    times, rows = samples[stream_id]
                    times.append(time_ns / NS_PER_S)
                    rows.append(values)
        return {
            stream_id: pd.DataFrame(rows, index=pd.Index(times, name="time"))
            for stream_id, (times, rows) in samples.items()
        }

    def _read(
        self, *message_types: type[Message]
    ) -> Iterator[tuple[int, Message, Declarations]]:
        """The samples of the given types, also inside the frames, in the
        time window, with the declarations resolving their ids."""
        with self._open() as reader:
            for time_ns, item in reader.items(*message_types):
                if time_ns is not None and self._contains(time_ns):
                    yield time_ns, item, reader.declarations

    def _last_keyframe(
        self, time_ns: int | None = None, frame: int | None = None
    ) -> Keyframe | None:
        metrics = self._file.metrics
        keyframes = metrics.keyframes if metrics else []
        return last_keyframe(keyframes, time_ns, frame)

    def _open(self, keyframe: Keyframe | None = None) -> SampleStreamReader:
        offset = 0 if keyframe is None else keyframe.offset
        reader = SampleStreamReader.open(self.path, offset)
        if offset > 0:
            # Each id is declared once, possibly in an earlier segment.
            reader.declarations = self._file.declarations
        return reader


def _to_ns(time_s: float) -> int:
    return round(time_s * NS_PER_S)


# The settings of setup() recorded outside the frames.
_SETUP_SAMPLE_TYPES = (
    ScreenUpdate,
    QualitySettingsUpdate,
    XRSettingsUpdate,
    AudioSettingsUpdate,
    InputSystemSettingsUpdate,
)

# The events of the session, about no object.
_SESSION_EVENT_TYPES = (FrameStats, XRPerformanceNotification, HapticImpulse)

_ID_COLUMNS = {
    Kind.COMPONENT_UPDATE: ["object", "guid", "component"],
    Kind.COMPONENT_EVENT: ["object", "guid", "component"],
    Kind.ASSET_UPDATE: ["guid"],
    Kind.GLOBAL: [],
}


@functools.cache
def _state_types() -> dict[str, type[Message]]:
    return {
        type_name_of(t.DESCRIPTOR): t
        for t in all_message_types()
        if classify(t.DESCRIPTOR)
        in (Kind.COMPONENT_UPDATE, Kind.ASSET_UPDATE, Kind.GLOBAL)
        and t.DESCRIPTOR.name.endswith(("Update", "Settings"))
    }


@functools.cache
def _destroy_types(kind: Kind) -> tuple[type[Message], ...]:
    """The samples destroying what the states of a kind are about."""
    if kind is Kind.COMPONENT_UPDATE:
        destroys = (Kind.COMPONENT_DESTROY,)
        types = (GameObjectDestroy,)
    elif kind is Kind.ASSET_UPDATE:
        destroys = (Kind.ASSET_DESTROY,)
        types = ()
    else:
        return ()
    return types + tuple(
        t for t in all_message_types() if classify(t.DESCRIPTOR) in destroys
    )


@functools.cache
def _event_types() -> dict[str, type[Message]]:
    return {
        type_name_of(t.DESCRIPTOR): t
        for t in all_message_types()
        if classify(t.DESCRIPTOR) is Kind.COMPONENT_EVENT
        or t in _SESSION_EVENT_TYPES
    }


def _state_changes(
    items: Iterable[tuple[int | None, Message]],
    destroys: tuple[type[Message], ...],
    ids_of: Callable[[Message], dict | None],
    declarations: Declarations,
    guids: set[UUID] | None = None,
) -> Iterator[tuple[int | None, Hashable, dict | None, Message | None]]:
    """Merges updates into the full states that they change.

    Args:
        items: Updates, and destructions of what they are about, with their
            time in ns.
        destroys: The types of the destructions.
        ids_of: The ids of what an update is about, None to skip it.
        declarations: Resolve the ids of the destructions.
        guids: The game objects whose updates to keep, all if None.

    Yields:
        (time in ns, key of the state, ids, full state) for each change, or
        None ids and state for each state of a destroyed component, game
        object or asset. A state recorded again (by a keyframe) is no change.
    """
    states: dict[Hashable, Message] = {}
    # The keys of the states of each component, game object or asset.
    owned: dict[UUID, set] = {}
    for time_ns, update in items:
        if isinstance(update, destroys):
            guid = declarations.guid(update.ListFields()[0][1])
            for key in owned.pop(guid, ()):
                states.pop(key, None)
                yield time_ns, key, None, None
            continue
        ids = ids_of(update)
        if ids is None or (guids is not None and ids.get("guid") not in guids):
            continue
        key = (ids.get("component", ids.get("guid")), state_key(update))
        previous = states.get(key)
        state = merge(previous, update)
        if state == previous:
            continue
        states[key] = state
        for guid in (ids.get("component"), ids.get("guid")):
            owned.setdefault(guid, set()).add(key)
        yield time_ns, key, ids, state


def _lookup(types: dict[str, type[Message]], type_name: str) -> type[Message]:
    if type_name not in types:
        raise ValueError(f"No type {type_name!r}, among {sorted(types)}.")
    return types[type_name]


def _fields(message: Message, declarations: Declarations) -> dict:
    """The recorded fields of a message, without what it is about."""
    fields = flatten(message, declarations)
    if classify(message.DESCRIPTOR) is not Kind.GLOBAL:
        fields.pop(message.DESCRIPTOR.fields[0].name, None)
    return fields


def _describe(game_object: Object) -> str:
    destroyed = "" if game_object.destroyed is None else game_object.destroyed
    return (
        f"{game_object.path!r} ({game_object.guid}, "
        f"{game_object.created}-{destroyed} s)"
    )


class _RecordFile:
    """What is read once from a record file, shared by its time windows."""

    def __init__(self, path: str):
        self.path = path

    @cached_property
    def metadata(self) -> RecordMetadata:
        return decode_record_metadata(self.path)

    @cached_property
    def metrics(self) -> RecordMetrics | None:
        try:
            return decode_record_metrics(self.path)
        except (OSError, DecodeError) as e:
            # The .meta is rewritten in place while recording: a crash can
            # leave it partly written.
            warn(
                f"Unreadable .meta file for {self.path} ({e}): seeking "
                "decodes from the start."
            )
            return None

    @cached_property
    def sparse_samples(self) -> dict[type[Message], list[tuple[int, Message]]]:
        """The markers, and the openings and clock offsets of the LSL streams,
        by type: few samples, outside the frames, read in one pass."""
        samples = {Marker: [], StreamOpen: [], StreamClockOffset: []}
        with SampleStreamReader.open(self.path) as reader:
            for time_ns, sample in reader.samples(*samples):
                samples[type(sample)].append((time_ns, sample))
        return samples

    @cached_property
    def marker_times(self) -> dict[str, float]:
        """The time of the first marker of each label."""
        times = {}
        for time_ns, marker in self.sparse_samples[Marker]:
            if time_ns is not None:
                times.setdefault(marker.label, time_ns / NS_PER_S)
        return times

    @cached_property
    def declarations(self) -> Declarations:
        """The declarations of every id of the record."""
        with SampleStreamReader.open(self.path) as reader:
            for _ in reader.samples(*IDENTIFIER_TYPES):
                pass
            return reader.declarations

    @cached_property
    def tracks(self) -> TransformTracks:
        tracks, declarations = read_transform_tracks(self.path)
        # Its pass over the file read every declaration.
        vars(self).setdefault("declarations", declarations)
        return tracks

    @cached_property
    def paths(self) -> dict[UUID, str]:
        """The path of each game object."""
        return dict(zip(self.tracks.game_object_guids, self.tracks.paths))
