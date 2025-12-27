"""
Main entry point for the Hello World application.
"""

import sys
from .cli import main_cli


def main():
    """Main entry point."""
    try:
        main_cli()
    except KeyboardInterrupt:
        print("\nGoodbye! 👋")
        sys.exit(0)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
