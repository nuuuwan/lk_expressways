from datetime import datetime


class CompletionMixin:
    def _draw_completions(self, axes, locations, segments):
        for segment in segments:
            completion = segment["completion"]
            start_name = segment["from"]
            end_name = segment["to"]
            if (
                segment["status"] == "completed"
                or completion is None
                or start_name is None
                or end_name is None
            ):
                continue
            start = locations[start_name]
            end = locations[end_name]
            midpoint = (
                (start[1] + end[1]) / 2,
                (start[0] + end[0]) / 2,
            )
            axes.annotate(
                self._format_completion(completion),
                midpoint,
                xytext=(0, -15),
                textcoords="offset points",
                ha="center",
                fontsize=7,
                color="#333333",
                bbox={
                    "boxstyle": "round,pad=0.2",
                    "facecolor": "white",
                    "edgecolor": "none",
                    "alpha": 0.9,
                },
                zorder=4,
            )

    def _format_completion(self, completion):
        if completion.startswith("mid-"):
            completion = f"{completion[4:]}-06"
        return datetime.strptime(completion, "%Y-%m").strftime("%Y %B")
