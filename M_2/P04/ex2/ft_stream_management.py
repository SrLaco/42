#!/usr/bin/env python3
import sys


def recover_ancient_text(filename: str) -> str | None:
    """Opens, reads, and displays the contents of a text file."""
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")

    try:
        file_obj = open(filename, "r")
    except OSError as e:
        print(
            f"[STDERR] Error opening file '{filename}': {e}",
            file=sys.stderr
        )
        return None

    try:
        content: str = file_obj.read()
        print("---")
        print()
        print(content)
        print()
        print("---")
        return content
    finally:
        file_obj.close()
        print(f"File '{filename}' closed.")


def transform_data(content: str) -> str:
    """Appends '#' to the end of each line of the archive"""
    lines: list[str] = content.splitlines()
    transformed: str = "\n".join([f"{line}#" for line in lines])

    print("Transform data:")
    print("---")
    print()
    print(transformed)
    print()
    print("---")
    return transformed


def save_archive(content: str) -> None:
    """Saves the transformed content to a file named by the user"""
    print("Enter new file name (or empty): ", end="", flush=True)
    new_filename: str = sys.stdin.readline().rstrip("\n").strip()

    if not new_filename:
        print("Not saving data.")
        return

    print(f"Saving data to '{new_filename}'")
    try:
        new_file = open(new_filename, "w")
    except OSError as e:
        print(
            f"[STDERR] Error creating file '{new_filename}': {e}",
            file=sys.stderr
        )
        return

    try:
        new_file.write(content + "\n")
        print(f"Data saved in file '{new_filename}'.")
    finally:
        new_file.close()


def main() -> None:
    """Validates command-line arguments and triggers file recovery."""
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>", file=sys.stderr)
        return

    content: str | None = recover_ancient_text(sys.argv[1])
    if content is not None:
        transformed: str = transform_data(content)
        save_archive(transformed)


if __name__ == "__main__":
    main()
