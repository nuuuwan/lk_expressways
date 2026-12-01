from matplotlib.lines import Line2D


class StatusMixin:
    COLORS = {
        "completed": "#00843d",
        "under_construction": "#e86a17",
        "construction_commencement_announced": "#c8102e",
        "planned": "#a7a9ac",
        "feasibility_study": "#a7a9ac",
        "alignment_unconfirmed": "#6d6e71",
    }

    LABELS = {
        "completed": "Completed",
        "under_construction": "Under construction",
        "construction_commencement_announced": "Construction announced",
        "planned": "Planned / feasibility study",
        "alignment_unconfirmed": "Alignment unconfirmed",
    }

    ORDER = (
        "completed",
        "under_construction",
        "construction_commencement_announced",
        "planned",
        "alignment_unconfirmed",
    )

    def _edge_status(self, route, start_name, segments):
        names = route["locations"]
        edge_index = names.index(start_name)
        for segment in segments:
            start = segment["from"]
            end = segment["to"]
            if start in names and end in names:
                limits = sorted((names.index(start), names.index(end)))
                if limits[0] <= edge_index < limits[1]:
                    return segment["status"]
        raise ValueError(
            f"Missing status for {route['name']} at {start_name}"
        )

    def _legend(self, segments):
        statuses = {
            self._legend_status(segment["status"]) for segment in segments
        }
        return [
            Line2D(
                [0],
                [0],
                color=self.COLORS[status],
                linewidth=7,
                label=self.LABELS[status],
            )
            for status in self.ORDER
            if status in statuses
        ]

    def _legend_status(self, status):
        if status == "feasibility_study":
            return "planned"
        return status
