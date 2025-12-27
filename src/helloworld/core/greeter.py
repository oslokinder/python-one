"""
Core greeting functionality.
"""


class Greeter:
    """Greeter class that handles greeting logic."""

    def __init__(self, name: str = "World"):
        self.name = name

    def greet(self, greeting_type: str = "hello") -> str:
        """
        Generate a greeting message.

        Args:
            greeting_type: Type of greeting ('hello', 'hi', 'welcome')

        Returns:
            Greeting message string
        """
        greetings = {
            "hello": f"Hello, {self.name}!",
            "hi": f"Hi {self.name}! 👋",
            "welcome": f"Welcome, {self.name}!",
            "formal": f"Good day, {self.name}.",
        }

        return greetings.get(greeting_type.lower(), f"Hello, {self.name}!")

    def greet_multiple(self, names: list) -> str:
        """Greet multiple people."""
        if not names:
            return "Hello, everyone!"

        if len(names) == 1:
            return f"Hello, {names[0]}!"

        last_name = names[-1]
        other_names = ", ".join(names[:-1])
        return f"Hello, {other_names}, and {last_name}!"
