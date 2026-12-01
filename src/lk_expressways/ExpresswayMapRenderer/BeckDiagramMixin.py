import matplotlib.pyplot as plt


class BeckDiagramMixin:
    def _render_diagram(
        self, output, width, height, locations, routes, segments
    ):
        figure, axes = plt.subplots(
            figsize=(width / 100, height / 100), dpi=100
        )
        self._draw_routes(axes, locations, routes, segments)
        self._draw_completions(axes, locations, segments)
        self._draw_stations(axes, locations, routes, segments)
        self._style_axes(axes, locations, segments)
        figure.savefig(output, dpi=100, facecolor="white")
        plt.close(figure)

    def _style_axes(self, axes, locations, segments):
        longitudes = [point[1] for point in locations.values()]
        latitudes = [point[0] for point in locations.values()]
        axes.set_xlim(min(longitudes) - 0.15, max(longitudes) + 0.25)
        axes.set_ylim(min(latitudes) - 0.15, max(latitudes) + 0.2)
        axes.set_aspect("equal")
        axes.set_axis_off()
        axes.set_title(
            "Sri Lanka Expressways",
            loc="left",
            fontsize=25,
            fontweight="bold",
        )
        axes.legend(
            handles=self._legend(segments),
            loc="lower left",
            frameon=False,
            fontsize=9,
        )
