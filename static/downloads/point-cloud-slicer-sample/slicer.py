"""Sanitized point-cloud slicer example using only the Python standard library.

The sample preserves the central idea of the project: select narrow bands of
surface points, reject disconnected candidates, turn each band into an ordered
trajectory pass, and alternate pass direction.

It deliberately excludes camera drivers, PCL bindings, calibration data,
networking, and robot-control commands.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
import random
from typing import Iterable


Point = tuple[float, float, float]


@dataclass(frozen=True)
class SlicerConfig:
    slicing_axis: int = 1
    travel_axis: int = 0
    surface_axis: int = 2
    pass_spacing: float = 0.08
    band_half_width: float = 0.025
    sample_spacing: float = 0.04
    maximum_gap: float = 0.12
    surface_side: str = "max"


def _validate(points: Iterable[Point], config: SlicerConfig) -> list[Point]:
    axes = {config.slicing_axis, config.travel_axis, config.surface_axis}
    if axes != {0, 1, 2}:
        raise ValueError("slicing, travel, and surface axes must be different")
    if config.surface_side not in {"min", "max"}:
        raise ValueError("surface_side must be 'min' or 'max'")
    if min(
        config.pass_spacing,
        config.band_half_width,
        config.sample_spacing,
        config.maximum_gap,
    ) <= 0:
        raise ValueError("all distance parameters must be positive")

    cloud: list[Point] = []
    for point in points:
        if len(point) != 3:
            raise ValueError("each point must contain x, y, and z")
        converted = (float(point[0]), float(point[1]), float(point[2]))
        if all(math.isfinite(value) for value in converted):
            cloud.append(converted)
    return cloud


def _largest_contiguous_run(
    candidates: list[Point],
    travel_axis: int,
    maximum_gap: float,
) -> list[Point]:
    """Keep the longest run along the travel direction.

    A large gap usually indicates that a candidate belongs to another object or
    to background geometry instead of the desired trajectory.
    """
    if len(candidates) < 2:
        return candidates

    ordered = sorted(candidates, key=lambda point: point[travel_axis])
    runs: list[list[Point]] = [[ordered[0]]]
    for previous, current in zip(ordered, ordered[1:]):
        gap = current[travel_axis] - previous[travel_axis]
        if gap > maximum_gap:
            runs.append([])
        runs[-1].append(current)
    return max(runs, key=len)


def _sample_surface_pass(
    candidates: list[Point],
    config: SlicerConfig,
) -> list[Point]:
    """Choose one surface point per travel-direction bin."""
    if not candidates:
        return []

    origin = min(point[config.travel_axis] for point in candidates)
    groups: dict[int, list[Point]] = {}
    for point in candidates:
        bin_id = math.floor(
            (point[config.travel_axis] - origin) / config.sample_spacing
        )
        groups.setdefault(bin_id, []).append(point)

    path: list[Point] = []
    for _, group in sorted(groups.items()):
        ordered_surface = sorted(
            group,
            key=lambda point: point[config.surface_axis],
        )
        fraction = 0.9 if config.surface_side == "max" else 0.1
        robust_index = round(fraction * (len(ordered_surface) - 1))
        path.append(ordered_surface[robust_index])
    return sorted(path, key=lambda point: point[config.travel_axis])


def generate_surface_path(
    points: Iterable[Point],
    config: SlicerConfig = SlicerConfig(),
) -> list[list[Point]]:
    """Generate ordered, alternating passes over a measured surface."""
    cloud = _validate(points, config)
    if not cloud:
        return []

    slicing_values = sorted(point[config.slicing_axis] for point in cloud)
    lower_index = round(0.05 * (len(slicing_values) - 1))
    upper_index = round(0.95 * (len(slicing_values) - 1))
    plane_position = slicing_values[lower_index] + config.band_half_width
    stop = slicing_values[upper_index] - config.band_half_width

    passes: list[list[Point]] = []
    pass_number = 0
    while plane_position <= stop + config.pass_spacing / 2:
        candidates = [
            point
            for point in cloud
            if abs(point[config.slicing_axis] - plane_position)
            <= config.band_half_width
        ]
        candidates = _largest_contiguous_run(
            candidates,
            travel_axis=config.travel_axis,
            maximum_gap=config.maximum_gap,
        )
        path_pass = _sample_surface_pass(candidates, config)

        if len(path_pass) >= 2:
            if pass_number % 2 == 1:
                path_pass.reverse()
            passes.append(path_pass)

        plane_position += config.pass_spacing
        pass_number += 1

    return passes


def make_demo_cloud(seed: int = 7) -> list[Point]:
    """Create a curved surface with unrelated background/outlier points."""
    rng = random.Random(seed)
    surface: list[Point] = []
    for y_index in range(60):
        y = -0.4 + 0.8 * y_index / 59
        for x_index in range(90):
            x = -0.6 + 1.2 * x_index / 89
            z = 0.18 + 0.08 * math.cos(2.8 * x) + 0.03 * math.sin(4.0 * y)
            surface.append(
                (
                    x + rng.gauss(0.0, 0.002),
                    y + rng.gauss(0.0, 0.002),
                    z + rng.gauss(0.0, 0.002),
                )
            )

    outliers = [
        (
            rng.uniform(-1.4, 1.4),
            rng.uniform(-0.8, 0.8),
            rng.uniform(-0.2, 0.7),
        )
        for _ in range(450)
    ]
    return surface + outliers


def main() -> None:
    cloud = make_demo_cloud()
    passes = generate_surface_path(cloud)
    trajectory_points = sum(len(path_pass) for path_pass in passes)

    print(f"input points: {len(cloud)}")
    print(f"generated passes: {len(passes)}")
    print(f"trajectory points: {trajectory_points}")
    if passes:
        print("first pass start:", tuple(round(value, 4) for value in passes[0][0]))
        print("first pass end:  ", tuple(round(value, 4) for value in passes[0][-1]))


if __name__ == "__main__":
    main()
