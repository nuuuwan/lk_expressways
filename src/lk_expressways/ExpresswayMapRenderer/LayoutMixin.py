import math


class LayoutMixin:
    def _validate_directions(self, diagram, actual, routes):
        for route in routes:
            names = route["locations"]
            for start_name, end_name in zip(names, names[1:]):
                expected = self._nearest_direction(
                    actual[start_name], actual[end_name]
                )
                found = self._diagram_direction(
                    diagram[start_name], diagram[end_name]
                )
                if found != expected:
                    raise ValueError(
                        f"Incorrect direction in {route['name']}"
                    )

    def _nearest_direction(self, start, end):
        latitude = math.radians((start[0] + end[0]) / 2)
        vertical = end[0] - start[0]
        horizontal = (end[1] - start[1]) * math.cos(latitude)
        sector = round(math.atan2(vertical, horizontal) / (math.pi / 4))
        angle = sector * math.pi / 4
        return round(math.sin(angle)), round(math.cos(angle))

    def _diagram_direction(self, start, end):
        vertical = end[0] - start[0]
        horizontal = end[1] - start[1]
        return self._sign(vertical), self._sign(horizontal)

    def _sign(self, value):
        return (value > 0) - (value < 0)
