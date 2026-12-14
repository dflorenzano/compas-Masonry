"""A result table in a window with a monospace font."""


def show_report(text: str, title: str) -> None:
    """Show `text` in compas_rui's InfoForm, with a monospace font.

    The Command History panel uses a proportional font and no setting changes it
    (Rhino 8 for Mac), so the padded columns of the result tables drift there;
    tabs do not line up either (triage B10). The commands still print the same
    text to the Command History, where it stays after this window is closed.

    Eto and compas_rui are imported here, not at module level, so the commands
    that call this can still be loaded headless by the tests.

    """
    import Eto.Drawing  # type: ignore
    import Eto.Forms  # type: ignore

    from compas_rui.forms import InfoForm

    form = InfoForm(text, title=title)
    for control in form.Children:
        if isinstance(control, Eto.Forms.TextArea):
            control.Font = Eto.Drawing.Fonts.Monospace(12)
    form.show()
