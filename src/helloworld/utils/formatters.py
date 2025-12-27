"""
Text formatting utilities.
"""


def format_message(message: str, style: str = "normal") -> str:
    """
    Format a message with different styles.

    Args:
        message: The message to format
        style: Formatting style ('normal', 'uppercase', 'lowercase', 'title')

    Returns:
        Formatted message
    """
    styles = {
        "normal": message,
        "uppercase": message.upper(),
        "lowercase": message.lower(),
        "title": message.title(),
        "excited": f"{message}!!!",
    }

    return styles.get(style, message)


def add_border(message: str, border_char: str = "*") -> str:
    """
    Add a border around a message.

    Args:
        message: Message to border
        border_char: Character to use for border

    Returns:
        Message with border
    """
    border = border_char * (len(message) + 4)
    return f"{border}\n{border_char} {message} {border_char}\n{border}"
