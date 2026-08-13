from __future__ import annotations

from pathlib import Path
import typing as t

import rio

# from . import components as comps
from . import persistence


async def on_app_start(app: rio.App) -> None:
    pers = persistence.Persistence(Path("user.db"))
    app.default_attachments.append(pers)


theme = rio.Theme.from_colors(
    primary_color=rio.Color.from_hex("01dffdff"),
    secondary_color=rio.Color.from_hex("0083ffff"),
    mode="dark",
)


# Create the Rio app
app = rio.App(
    name="webapp",
    theme=theme,
    assets_dir=Path(__file__).parent / "assets",
)
