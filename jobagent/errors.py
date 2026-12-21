"""Errors shared by the tools."""


class ToolError(Exception):
    """A tool could not do its job because of bad input or missing data.

    The agent loop (Phase 2) catches this and sends the message back to the
    model as an error result, so the model can correct itself. Any other
    exception is a bug in our code and should not be hidden.
    """
