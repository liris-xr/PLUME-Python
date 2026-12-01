from plume.decoder.record_reader import RecordReader
from plume.proxy.unity.xritk_interaction import XRITKInteractionType
from plume.sample.unity.identifiers_pb2 import (
    ComponentIdentifier,
    SceneIdentifier,
)
from plume.sample.unity.scene_pb2 import LoadScene
from plume.sample.unity.xritk.xr_base_interactable_pb2 import (
    XRBaseInteractableCreate,
    XRBaseInteractableUpdate,
)
from plume.sample.unity.xritk.xr_base_interactor_pb2 import (
    XRBaseInteractorCreate,
)
from plume.sample.unity.xritk.xritk_interaction_pb2 import (
    XRITKInteraction,
    XRITKInteractionType as XRITKInteractionTypeSample,
)
from records import created, frame, game_object, write_record

SCENE = SceneIdentifier(
    guid="00000000-0000-0000-0000-00000000000a", name="Main", runtime_id=7
)
CUP, LEFT, RIGHT = 1, 2, 3
NAMES = {CUP: "cup", LEFT: "left", RIGHT: "right"}


def component(index):
    return ComponentIdentifier(
        guid=f"00000000-0000-0000-0002-{index:012x}",
        game_object=game_object(index),
    )


def interactors(*indices):
    return XRBaseInteractableUpdate.Interactors(
        ids=[component(i) for i in indices]
    )


def cup_state(hovering, selecting):
    return XRBaseInteractableUpdate(
        component=component(CUP),
        hovering=interactors(*hovering),
        selecting=interactors(*selecting),
    )


def objects():
    return [
        LoadScene(scene=SCENE),
        *(m for i in NAMES for m in created(i, SCENE, NAMES[i])),
        XRBaseInteractableCreate(component=component(CUP)),
        XRBaseInteractorCreate(component=component(LEFT)),
        XRBaseInteractorCreate(component=component(RIGHT)),
    ]


def held(state):
    """The names of the interactors hovering and selecting the cup."""
    cup = state.game_objects.first_with_name("cup")
    interactable = cup.components.with_type_name("XRBaseInteractable")[0]

    def names(interactors):
        if interactors is None:
            return None
        game_objects = state.game_objects.with_guids(
            [i.game_object.guid for i in interactors.ids]
        )
        return [g.name for g in game_objects]

    # Not an attribute before the first update.
    return (
        names(getattr(interactable, "hovering", None)),
        names(getattr(interactable, "selecting", None)),
    )


def test_interaction_state_is_read_and_seeked(tmp_path):
    path = tmp_path / "record.plm"
    select_right = XRITKInteraction(
        interactable=component(CUP),
        interactor=component(RIGHT),
        type=XRITKInteractionTypeSample.XRITK_INTERACTION_TYPE_SELECT_ENTER,
    )
    write_record(
        path,
        [
            [
                (frame(1, *objects(), keyframe=True), 10),
                (frame(2, cup_state([LEFT], [LEFT])), 20),
                (
                    frame(
                        3, cup_state([LEFT, RIGHT], [LEFT, RIGHT]), select_right
                    ),
                    30,
                ),
                (frame(4, cup_state([RIGHT], [])), 40),
            ],
            [
                (
                    frame(
                        5, *objects(), cup_state([RIGHT], []), keyframe=True
                    ),
                    50,
                ),
                (
                    frame(
                        6,
                        XRBaseInteractableUpdate(
                            component=component(CUP), enabled=False
                        ),
                    ),
                    60,
                ),
            ],
        ],
    )

    with RecordReader(str(path)) as reader:
        states = [held(f) for f in reader.frames]
        assert states == [
            (None, None),
            (["left"], ["left"]),
            (["left", "right"], ["left", "right"]),
            (["right"], []),
            (["right"], []),
            (["right"], []),
        ]

        # The keyframe alone tells the cup is hovered.
        assert held(reader.frame_at(frame_number=5)) == (["right"], [])

        # State is not turned into events, and events stay per frame.
        with_events = reader.frame_at(frame_number=3)
        assert [i.type for i in with_events.xritk_interactions] == [
            XRITKInteractionType.SELECT_ENTER
        ]
