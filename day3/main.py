from math import sqrt


def process_input(filename):
    with open(filename, mode="r") as file:
        contents = [i.strip() for i in file.readlines()]
    return contents


def get_points(grid):
    points = []
    for i in range(len(grid)):
        row = grid[i]
        for j in range(len(row)):
            if row[j] == "#":
                points.append((i, j))
    return set(points)


def get_points_list(grid):
    points = []
    for i in range(len(grid)):
        row = grid[i]
        for j in range(len(row)):
            if row[j] == "#":
                points.append((i, j))
    return points


def find_dist(x1, y1, x2, y2):
    return sqrt(((y2 - y1) ** 2) + ((x2 - x1) ** 2))


# grid = process_input("input.txt")
# print(grid)
# print(len(grid))
# print(len(grid[0]))


def part1(grid):
    points = get_points(grid)
    # print(grid)
    # print(points)

    dictionary = {}  # contains all possible side lengths of the square

    # Maximum square size of the grid is the number of rows and number of columns and min size is 2x2

    # for i in range(2, len(grid) + 1):
    #    dictionary[i] = []

    res = 0

    for offset in range(1, len(grid) + 1):
        for i in range(len(grid)):
            row = grid[i]
            for j in range(len(row)):
                if (
                    (i, j) in points
                    and (i + offset, j) in points
                    and (i, j + offset) in points
                    and (i + offset, j + offset) in points
                ):
                    res += 1

    return res


grid = process_input("input.txt")
# print(part1(grid))


def part2(grid):
    """
    https://math.stackexchange.com/questions/506785/given-two-diagonally-opposite-points-on-a-square-how-to-calculate-the-other-two
    https://stackoverflow.com/questions/3831144/finding-the-squares-in-a-plane-given-n-points
    """
    points = get_points(grid)
    points_list = get_points_list(grid)

    res = 0
    for i in range(len(points)):
        for j in range(len(points)):
            if i == j:
                continue

            x1, y1 = points_list[i]
            x2, y2 = points_list[j]

            xc = (x1 + x2) / 2
            yc = (y1 + y2) / 2
            xd = (x1 - x2) / 2
            yd = (y1 - y2) / 2

            x3 = xc - yd
            y3 = yc + xd
            x4 = xc + yd
            y4 = yc - xd

            if (
                (x1, y1) in points
                and (x2, y2) in points
                and (x3, y3) in points
                and (x4, y4) in points
            ):
                res += 1
    return res // 4


print(part2(grid))
