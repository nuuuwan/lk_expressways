import math


class RouteDrawingMixin:
    def _draw_routes(self, axes, locations, routes, segments):
        for route in routes:
            names = route["locations"]
            points = [
                (locations[name][1], locations[name][0]) for name in names
            ]
            statuses = [
                self._edge_status(route, name, segments)
                for name in names[:-1]
            ]
            self._draw_status_runs(axes, points, statuses)

    def _draw_status_runs(self, axes, points, statuses):
        start = 0
        for index in range(1, len(statuses) + 1):
            at_end = index == len(statuses)
            changed = not at_end and statuses[index] != statuses[start]
            if at_end or changed:
                run = points[slice(start, index + 1)]
                axes.plot(
                    [point[0] for point in run],
                    [point[1] for point in run],
                    color=self.COLORS[statuses[start]],
                    linewidth=8,
                    solid_capstyle="butt",
                    solid_joinstyle="round",
                    zorder=1,
                )
                start = index

    def _unit(self, start, end):
        horizontal = end[0] - start[0]
        vertical = end[1] - start[1]
        length = math.hypot(horizontal, vertical)
        return horizontal / length, vertical / length
