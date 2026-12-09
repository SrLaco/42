#!/usr/bin/env python3

def secure_archive(
        filename: str,
        action: str = "read",
        content: str = ""
) -> tuple[bool, str]:
    """Provides safe access to any file using context managers"""
    try:
        if action == "read":
            with open(filename, "r") as file_obj:
                data: str = file_obj.read()
                return (True, data)
        elif action == "write":
            with open(filename, "w") as file_obj:
                file_obj.write(content)
                return (True, 'Content successfully written to file')
        else:
            return (False, f"Invalid action: '{action}'")
    except OSError as e:
        return (False, str(e))


def main() -> None:
    """Executes security operations test cases for vault archive handling."""
    print("=== Cyber Archives Security ===")
    print()
    print("Using 'secure_archive' to read from a nonexistent file:")
    res1: tuple[bool, str] = secure_archive("/not/existing/file")
    print(res1)
    print()
    print("Using 'secure_archive' to read from an inaccessible file:")
    res2: tuple[bool, str] = secure_archive("/etc/master.passwd")
    print(res2)
    print()
    print("Using 'secure_archive' to read from a regular file:")
    res3: tuple[bool, str] = secure_archive("ancient_fragment.txt")
    print(res3)
    print()
    print("Using 'secure_archive' to write previous content to a new file:")
    res4: tuple[bool, str] = secure_archive(
        "vault_backup.txt", "write", res3[1]
    )
    print(res4)
    return


if __name__ == "__main__":
    main()
