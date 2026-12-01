from __future__ import annotations

import json
from pathlib import Path

from lk_expressways.ExpresswayMapRenderer.BeckDiagramMixin import (
    BeckDiagramMixin,
)
from lk_expressways.ExpresswayMapRenderer.CompletionMixin import (
    CompletionMixin,
)
from lk_expressways.ExpresswayMapRenderer.LayoutMixin import LayoutMixin
from lk_expressways.ExpresswayMapRenderer.RouteDrawingMixin import (
    RouteDrawingMixin,
)
from lk_expressways.ExpresswayMapRenderer.StationMixin import StationMixin
from lk_expressways.ExpresswayMapRenderer.StatusMixin import StatusMixin


class ExpresswayMapRenderer(
    BeckDiagramMixin,
    CompletionMixin,
    LayoutMixin,
    RouteDrawingMixin,
    StationMixin,
    StatusMixin,
):
    def __init__(self, data_dir: str | Path):
        self.data_dir = Path(data_dir)

    def render(
        self,
        output_path: str | Path,
        width: int = 1200,
        height: int = 1600,
    ) -> Path:
        if width < 100 or height < 100:
            raise ValueError("Map dimensions must be at least 100 pixels")
        locations = self._load("diagram_locations.json")
        actual_locations = self._load("locations.json")
        routes = self._load("expressway.json")
        segments = self._load("segments.json")
        self._validate_locations(locations, routes)
        self._validate_angles(locations, routes)
        self._validate_directions(locations, actual_locations, routes)
        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)
        self._render_diagram(
            output, width, height, locations, routes, segments
        )
        return output

    def _load(self, filename: str) -> object:
        with (self.data_dir / filename).open(encoding="utf-8") as file:
            return json.load(file)

    def _validate_locations(self, locations, routes):
        names = {name for route in routes for name in route["locations"]}
        missing = names - locations.keys()
        if missing:
            raise ValueError(
                f"Missing locations: {', '.join(sorted(missing))}"
            )

    def _validate_angles(self, locations, routes):
        for route in routes:
            points = [locations[name] for name in route["locations"]]
            for start, end in zip(points, points[1:]):
                vertical = end[0] - start[0]
                horizontal = end[1] - start[1]
                octilinear = (
                    vertical == 0
                    or horizontal == 0
                    or abs(vertical) == abs(horizontal)
                )
                if not octilinear:
                    raise ValueError(
                        f"Non-octilinear segment in {route['name']}"
                    )
