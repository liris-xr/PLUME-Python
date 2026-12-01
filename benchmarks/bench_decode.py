"""Times the decoding of PLUME records.

Usage: pixi run bench RECORD.plm [RECORD.plm ...] [--frames N] [--profile]
"""

import argparse
import cProfile
import pstats
import random
import statistics
import time

import plume
from plume.decoder.transform_tracks import read_transform_tracks

N_SEEKS = 20


def _timed(fn):
    start = time.perf_counter()
    result = fn()
    return time.perf_counter() - start, result


def _decode_frames(record: plume.Record, max_frames: int) -> tuple[int, float]:
    n_frames, last_time = 0, 0.0
    for frame in record.frames():
        n_frames += 1
        last_time = frame.time_s
        if n_frames == max_frames:
            break
    return n_frames, last_time


def bench(path: str, max_frames: int, profile: bool) -> None:
    print(path)
    record = plume.load(path)

    if profile:
        profiler = cProfile.Profile()
        profiler.runcall(_decode_frames, record, max_frames)
        pstats.Stats(profiler).sort_stats("tottime").print_stats(25)
        return

    seconds, (n_frames, end) = _timed(
        lambda: _decode_frames(record, max_frames)
    )
    print(f"  frames         {seconds:8.3f} s  ({n_frames} frames)")

    seconds, n = _timed(lambda: len(record.markers()))
    print(f"  markers        {seconds:8.3f} s  ({n})")

    seconds, n = _timed(lambda: len(record.inputs()))
    print(f"  input actions  {seconds:8.3f} s  ({n})")

    rng = random.Random(0)
    seeks = [
        _timed(lambda: record.at(rng.uniform(0, end)))[0]
        for _ in range(N_SEEKS)
    ]
    print(
        f"  random seek    {statistics.median(seeks):8.3f} s median, "
        f"{max(seeks):.3f} s max ({N_SEEKS} seeks)"
    )

    seconds, tracks = _timed(lambda: read_transform_tracks(path))
    print(f"  transform tracks {seconds:6.3f} s  ({len(tracks.guids)})")

    seconds, _ = _timed(lambda: tracks.world_matrices_at(int(end * 5e8)))
    print(f"  world matrices {seconds:8.3f} s  (at one time)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("records", nargs="+")
    parser.add_argument(
        "--frames",
        type=int,
        default=0,
        help="decode at most this many frames, and seek among them",
    )
    parser.add_argument(
        "--profile",
        action="store_true",
        help="profile the frame decoding instead of timing",
    )
    args = parser.parse_args()
    for path in args.records:
        bench(path, args.frames, args.profile)


if __name__ == "__main__":
    main()
