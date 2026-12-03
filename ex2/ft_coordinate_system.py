import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        text: str = input("Enter new coordinates as floats"
                          " in format 'x,y,z': ")
        parts: list[str] = text.split(",")
        try:
            x_str, y_str, z_str = parts
        except ValueError:
            print("Invalid syntax")
            continue
        current: str = x_str
        try:
            x: float = float(x_str)
            current = y_str
            y: float = float(y_str)
            current = z_str
            z: float = float(z_str)
        except ValueError as e:
            print(f"Error on parameter '{current.strip()}': {e}")
            continue
        return (x, y, z)


def main() -> None:
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    pos1: tuple[float, float, float] = get_player_pos()
    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")
    dist0: float = math.sqrt(pos1[0] ** 2 + pos1[1] ** 2 + pos1[2] ** 2)
    print(f"Distance to center: {round(dist0, 4)}")

    print("\nGet a second set of coordinates")
    pos2: tuple[float, float, float] = get_player_pos()
    dist: float = math.sqrt((pos2[0] - pos1[0]) ** 2
                            + (pos2[1] - pos1[1]) ** 2
                            + (pos2[2] - pos1[2]) ** 2)
    print(f"Distance between the 2 sets of coordinates: {round(dist, 4)}")


if __name__ == "__main__":
    main()
