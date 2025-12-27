"""
Command Line Interface for Hello World.
"""

import argparse
from typing import List, Optional
from .core.greeter import Greeter
from .utils.formatters import format_message, add_border
from .core.config import load_config


def main_cli(args: Optional[List[str]] = None):
    """
    Main CLI entry point.

    Args:
        args: Command line arguments (for testing)
    """
    config = load_config()

    parser = argparse.ArgumentParser(
        description="Hello World Greeter - A friendly greeting application",
        epilog="Example: hello-world --name Alice --greeting hi --style uppercase",
    )

    parser.add_argument(
        "-n",
        "--name",
        default=config.get("default_name", "World"),
        help="Name to greet (default: World)",
    )

    parser.add_argument(
        "-g",
        "--greeting",
        choices=["hello", "hi", "welcome", "formal"],
        default=config.get("default_greeting", "hello"),
        help="Type of greeting (default: hello)",
    )

    parser.add_argument(
        "-s",
        "--style",
        choices=["normal", "uppercase", "lowercase", "title", "excited"],
        default="normal",
        help="Output style (default: normal)",
    )

    parser.add_argument(
        "-b", "--border", action="store_true", help="Add border around message"
    )

    parser.add_argument("-v", "--version", action="version", version=f"%(prog)s 1.0.0")

    parser.add_argument("extra_names", nargs="*", help="Additional names to greet")

    # Parse arguments
    parsed_args = parser.parse_args(args)

    # Create greeter and generate message
    if parsed_args.extra_names:
        all_names = [parsed_args.name] + list(parsed_args.extra_names)
        greeter = Greeter("")  # Empty name since we'll use greet_multiple
        message = greeter.greet_multiple(all_names)
    else:
        greeter = Greeter(parsed_args.name)
        message = greeter.greet(parsed_args.greeting)

    # Apply formatting
    formatted_message = format_message(message, parsed_args.style)

    # Add border if requested
    if parsed_args.border:
        formatted_message = add_border(formatted_message)

    # Output the message
    print(formatted_message)


if __name__ == "__main__":
    main_cli()
