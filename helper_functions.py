def escape_quotes(text):
    """
    Escape double quotes and backslashes so text can safely pass through 
prompts/JSON-like strings.
    """
    if text is None:
        return ""
    return str(text).replace("\\", "\\\\").replace('"', '\\"')


def text_wrap(text, width=100):
    """
    Wrap long text for cleaner terminal output.
    """
    if text is None:
        return ""

    import textwrap
    return "\n".join(textwrap.wrap(str(text), width=width))

