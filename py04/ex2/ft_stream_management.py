import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return
    filename: str = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")
    try:
        f: typing.IO[str] = open(filename)
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{filename}': {e}\n")
        return
    try:
        content: str = f.read()
    except (OSError, UnicodeDecodeError) as e:
        sys.stderr.write(f"[STDERR] Error reading file '{filename}': {e}\n")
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

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    line_in: str = sys.stdin.readline()
    if line_in == "":
        print()
    new_name: str = line_in.rstrip("\n")
    if new_name == "":
        print("Not saving data.")
        return
    print(f"Saving data to '{new_name}'")
    try:
        out: typing.IO[str] = open(new_name, "w")
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{new_name}': {e}\n")
        print("Data not saved.")
        return
    try:
        out.write(transformed)
        out.close()
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error writing file '{new_name}': {e}\n")
        print("Data not saved.")
        return
    print(f"Data saved in file '{new_name}'.")


if __name__ == "__main__":
    main()