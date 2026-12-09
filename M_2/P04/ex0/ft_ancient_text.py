#!/usr/bin/env python3
import sys


def recover_ancient_text(filename: str) -> None:
    """Opens, reads, and displays the contents
    of a text file with error handling."""
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{filename}'")

    try:
        file_obj = open(filename, "r")
    except OSError as e:
        print(f"Error opening file '{filename}': {e}")
        return

    try:
        content: str = file_obj.read()
        print("---")
        print()
        print(content)
        print()
        print("---")
    finally:
        file_obj.close()
        print(f"File '{filename}' closed.")


def main() -> None:
    """Validates command-line arguments and triggers file recovery."""
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    recover_ancient_text(sys.argv[1])


if __name__ == "__main__":
    main()
