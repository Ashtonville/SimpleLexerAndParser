from io import StringIO


class StringBuilder:
    """A string builder class for efficient string concatenation."""
    def __init__(self):
        """Initialize an empty string builder."""
        self._file_str = StringIO()

    def append(self, text: str) -> None:
        """Append text to the builder.

        Args:
            text (str): Text to append
        """
        self._file_str.write(text)

    def __str__(self) -> str:
        """Get the built string.

        Returns:
            str: The complete string
        """
        return self._file_str.getvalue()
