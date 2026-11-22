import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        text = input("Enter new coordinates as floats in format 'x,y,z': ")
        parts = text.split(',')

        try:
            x_str, y_str, z_str = parts
        except ValueError:
            print("Invalid syntax")
            continue

        values: list[float] = []
        ok = True
        for p in (x_str, y_str, z_str):
            try:
                values.append(float(p))
            except ValueError as e:
                print(f"Error on parameter '{p.strip()}': {e}")
                ok = False
                break
        if ok:
            return (values[0], values[1], values[2])


def distance(a: tuple[float, float, float],
             b: tuple[float, float, float]) -> float:
    x1, y1, z1 = a
    x2, y2, z2 = b
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)


def main() -> None:
    print("=== Game Coordinate System ===")

    try:
        print("\nGet a first set of coordinates")
        pos1 = get_player_pos()
        print(f"Got a first tuple: {pos1}")
        print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")
        center = (0.0, 0.0, 0.0)
        print(f"Distance to center: {round(distance(center, pos1), 4)}")

        print("\nGet a second set of coordinates")
        pos2 = get_player_pos()
        print("Distance between the 2 sets of coordinates: "
              f"{round(distance(pos1, pos2), 4)}")
    except (EOFError, KeyboardInterrupt):
        print("\nInput interrupted - exiting.")


if __name__ == "__main__":
    main()
