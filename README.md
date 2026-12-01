# Sri Lanka Expressways

Render Sri Lanka's expressway network as a PNG diagram using the route
locations in `data/`. The result uses a Harry Beck-inspired schematic style:
strong route colors, right-angle paths, station labels, and interchange rings.
The schematic coordinates are stored separately from geographic coordinates
so busy junctions can be spaced clearly.
Every route segment is constrained to a multiple of 45 degrees.
Its direction is the 45-degree multiple nearest to the real geographic
orientation. Known projected completion dates appear beside unfinished
segments in full-year and full-month format. Ordinary stations
use one-sided notches, termini use double-sided notches, and direction
changes are gently rounded.

```python
from lk_expressways import ExpresswayMapRenderer

renderer = ExpresswayMapRenderer("data")
renderer.render("expressways.png")
```

Completed segments are green, construction is shown in orange and red, and
planned or unconfirmed segments use shades of gray. Stations shared by
multiple routes appear as larger interchange rings. E03 meets E02 at
Kerawalapitiya rather than Peliyagoda.
