from collections import defaultdict


class StationMixin:
    def _draw_stations(self, axes, locations, routes, segments):
        neighbors = self._neighbors(routes)
        for name in neighbors:
            point = locations[name]
            if len(neighbors[name]) > 2 or not neighbors[name]:
                self._draw_interchange(axes, point)
                self._draw_label(axes, name, point, (7, 5))
                continue
            tangent, color = self._station_style(
                name, locations, routes, segments
            )
            terminal = len(neighbors[name]) == 1
            normal = self._draw_notch(axes, point, tangent, terminal, color)
            offset = (normal[0] * 10, normal[1] * 10)
            if terminal:
                offset = (7, 5)
            self._draw_label(axes, name, point, offset)

    def _neighbors(self, routes):
        neighbors = defaultdict(set)
        for route in routes:
            names = route["locations"]
            for name in names:
                neighbors[name]
            for start, end in zip(names, names[1:]):
                neighbors[start].add(end)
                neighbors[end].add(start)
        return neighbors

    def _station_style(self, name, locations, routes, segments):
        for route in routes:
            names = route["locations"]
            if name in names:
                index = names.index(name)
                points = [
                    (locations[item][1], locations[item][0]) for item in names
                ]
                edge_index = min(index, len(names) - 2)
                status = self._edge_status(route, names[edge_index], segments)
                tangent = self._notch_tangent(points, index)
                return tangent, self.COLORS[status]
        raise ValueError(f"Missing route for {name}")

    def _notch_tangent(self, points, index):
        if index == len(points) - 1:
            return self._unit(points[index - 1], points[index])
        return self._unit(points[index], points[index + 1])

    def _draw_interchange(self, axes, point):
        axes.scatter(
            point[1],
            point[0],
            s=130,
            facecolor="white",
            edgecolor="#111111",
            linewidth=3.5,
            zorder=3,
        )

    def _draw_notch(self, axes, point, tangent, terminal, color):
        normal = (-tangent[1], tangent[0])
        start_scale = -0.16 if terminal else 0
        start = (
            point[1] + normal[0] * start_scale,
            point[0] + normal[1] * start_scale,
        )
        end = (
            point[1] + normal[0] * 0.16,
            point[0] + normal[1] * 0.16,
        )
        axes.plot(
            [start[0], end[0]],
            [start[1], end[1]],
            color=color,
            linewidth=4,
            solid_capstyle="butt",
            zorder=3,
        )
        return normal

    def _draw_label(self, axes, name, point, offset):
        horizontal = "left" if offset[0] >= 0 else "right"
        vertical = "bottom" if offset[1] >= 0 else "top"
        axes.annotate(
            name,
            (point[1], point[0]),
            xytext=offset,
            textcoords="offset points",
            ha=horizontal,
            va=vertical,
            fontsize=8,
            color="#111111",
            zorder=4,
        )
