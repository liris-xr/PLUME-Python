<div align="center">
    <a href="https://github.com/liris-xr/PLUME">
        <picture>
            <source media="(prefers-color-scheme: dark)" srcset="docs/imgs/plume_python_dark.png">
            <source media="(prefers-color-scheme: light)" srcset="docs/imgs/plume_python_light.png">
            <img alt="PLUME banner." src="docs/imgs/plume_python_light.png" width="350">
        </picture>
    </a><br/><br/>
    <p>
        <a href="https://opensource.org/license/gpl-3-0"><img alt="License badge" src="https://img.shields.io/badge/license-GPLv3-blue.svg"/></a>
        <a href="https://discord.gg/c3evqEWMge"><img alt="Discord badge" src="https://img.shields.io/discord/1151165491767935107?logo=discord&logoColor=white&label=discord"/></a>
    </p>
</div>
<p align="center">
    Charles Javerliat, Sophie Villenave, Pierre Raimbaud, Guillaume Lavoué
    <br />
    <em>IEEE Conference on Virtual Reality and 3D User Interfaces (Journal Track)</em>
    <br />
    <a href="https://www.youtube.com/watch?v=_6krSw7fNqg"><strong>Video »</strong></a>&emsp;
    <a href="https://hal.science/hal-04488824"><strong>Paper »</strong></a>&emsp;
    <a href="https://liris-xr.github.io/PLUME/"><strong>Explore the docs »</strong></a>
    <br />
</p>

PLUME Python is a Python package that allows you to load and extract data from PLUME record files. The package also comes with a set of utilities to simplify the conversion of the data into more commonly used formats in data analysis like pandas dataframe or CSV files. Embedded data such as LabStreamingLayer's samples can be exported to XDF files for external use in tools such as SigViewer, EEGLAB or MoBILAB.

## Getting Started

PLUME Python can be installed directly from PyPI (requires Python >= 3.10) using the following command:

```bash
pip install plume-python
```

Please refer to the [getting started guide](https://liris-xr.github.io/PLUME/get-started/) for information on getting started with PLUME-Python.

### Reading a record

Times are in seconds since the start of the record; a marker label can be
given instead of a time.

```python
import plume

record = plume.load("record.plm")  # Reads the game objects: seconds if large.

# Game objects, by name, path ("XR Origin/**/Main Camera"), glob or guid.
head = record.object("Main Camera")  # Raises if none or several match.
lights = record.objects(component="Light")
head.trajectory()                # time | x y z | qx qy qz qw (world space)
head.trajectory(rate=10)         # resampled at 10 Hz
head.distance_to("Table")        # time | distance

# Spans of a condition (dwell times, ...).
near = head.distance_to("Table") < 1.0
plume.intervals(near)            # start | end | duration

# The state of the scenes at a time, decoded from the nearest keyframe.
frame = record.at(12.0)  # Or record.at("trial_start"), record.at(frame=600).
sun = frame.object("Sun")  # Same queries as record.object().
print(sun.component("Light").intensity, sun.transform.world_position)
frame.to_df()  # guid | name | path | tag | ... | x y z | qx qy qz qw

# The state after each frame (one object updated in place).
for frame in record.frames(start=10.0, end=20.0):
    print(frame.time, len(frame.game_objects))

# The setup of the experiment: application, system, display, quality, time
# and XR settings when the record (or time window) starts.
record.setup()["SystemInfo"]     # operating_system, device_model, processor_type, ...

# Tables (pandas DataFrames).
record.markers()                 # time | label
record.inputs("*/Activate")      # time | action | type | phase | value | ...
record.devices()                 # id | connected | disconnected | layout | native | ...
record.bound_controls("XRI*")    # time | action | controls (path, device, space, ...)
record.tracking()                # time | device | position | rotation (XR poses)
record.interactions()            # time | type | interactor | interactable
record.streams()                 # LSL streams and their info
record.signal("EEG")             # one column per channel, indexed by time
record.states("Light")           # time | object | guid | component | intensity | color.r | ...
record.states("RenderSettings")  # any component, asset or scene type
record.events("ButtonClick")     # time | type | object | guid | component | ...
record.events("FrameStats")      # session events: frame timings, haptics, XR warnings
record.states("SessionState")    # time | application_focused | xr_focused | user_present

# The same API on a time window.
task = record.between("task_start", "task_end")

# Any recorded sample, as protobuf, with its time (None if timeless).
for time, sample in record.samples():
    ...

record.export_xdf("record.xdf")
record.export_csv("record_csv")  # objects, trajectories, markers, inputs, ...
```


## Documentation

The full documentation is available at [liris-xr.github.io/PLUME/](https://liris-xr.github.io/PLUME/). It includes a detailed description of the installation process, the file format specifications, the usage of the different tools, etc.

[![Button Docs]][Explore the docs]

## Contributing

Contributions are what make the open source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**. You can [open an issue](https://github.com/liris-xr/PLUME-Recorder/issues) to report a bug, request a feature, or submit a pull request.

### Development setup
Use the following commands to install the package in dev mode and run tests:
```sh
# Install the package with dev dependencies
make install
# Running tests locally with pytest
make tests
```

## Contact

Discord server **(Recommended)** <a href="https://discord.gg/c3evqEWMge">
            <img alt="Discord badge" src="https://img.shields.io/discord/1151165491767935107?logo=discord&logoColor=white&label=discord"/>
        </a>

Charles JAVERLIAT - charles.javerliat@gmail.com

Sophie VILLENAVE - sophie.villenave@ec-lyon.fr

## Citation
```
@article{javerliat_plume_2024,
	title = {{PLUME}: {Record}, {Replay}, {Analyze} and {Share} {User} {Behavior} in {6DoF} {XR} {Experiences}},
	url = {https://ieeexplore.ieee.org/document/10458415},
	doi = {10.1109/TVCG.2024.3372107},
	journal = {IEEE Transactions on Visualization and Computer Graphics},
	author = {Javerliat, Charles and Villenave, Sophie and Raimbaud, Pierre and Lavoué, Guillaume},
	year = {2024},
	note = {Conference Name: IEEE Transactions on Visualization and Computer Graphics},
	pages = {1--11}
}
```

[Button Docs]: https://img.shields.io/badge/Explore%20the%20docs-%E2%86%92-brightgreen
[Explore the docs]: https://liris-xr.github.io/PLUME/
