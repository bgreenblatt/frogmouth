from __future__ import annotations

from typing import Optional

from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Vertical
from textual.screen import ModalScreen
from textual.widgets import Input, Label


class SearchDialog(ModalScreen[Optional[str]]):
    """A modal dialog for searching text in the current document."""

    DEFAULT_CSS = """
    SearchDialog {
        align: center middle;
    }

    SearchDialog > Vertical {
        width: 60;
        height: auto;
        padding: 1 2;
        background: $panel;
        border: tall $primary;
    }

    SearchDialog Label {
        margin-bottom: 1;
    }
    """

    BINDINGS = [
        Binding("escape", "dismiss(None)", "Cancel"),
    ]

    def compose(self) -> ComposeResult:
        with Vertical():
            yield Label("Find in document:")
            yield Input(placeholder="Type search term and press Enter...")

    def on_input_submitted(self, event: Input.Submitted) -> None:
        self.dismiss(event.value.strip() or None)

