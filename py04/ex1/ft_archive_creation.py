import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return
    filename: str = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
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

    transformed: str = ""
    for line in content.splitlines():
        transformed += line + "#\n"
    print()
    print("Transform data:")
    print("---")
    print()
    print(transformed)
    print("---")

    try:
        new_name: str = input("Enter new file name (or empty): ")
    except EOFError:
        new_name = ""
        print()
    if new_name == "":
        print("Not saving data.")
        return
    print(f"Saving data to '{new_name}'")
    try:
        out: typing.IO[str] = open(new_name, "w")
    except OSError as e:
        print(f"Error opening file '{new_name}': {e}")
        print("Data not saved.")
        return
    try:
        out.write(transformed)
        out.close()
    except OSError as e:
        print(f"Error writing file '{new_name}': {e}")
        print("Data not saved.")
        return
    print(f"Data saved in file '{new_name}'.")


if __name__ == "__main__":
    main()