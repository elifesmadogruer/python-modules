import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    filename: str = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{filename}'")
    try:
        f: typing.IO[str] = open(filename)
    except OSError as e:
        print(f"Error opening file '{filename}': {e}")
        return
    try:
        content: str = f.read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error reading file '{filename}': {e}")
        return
    finally:
        f.close()
    print("---")
    print()
    print(content)
    print("---")
    print(f"File '{filename}' closed.")


if __name__ == "__main__":
    main()