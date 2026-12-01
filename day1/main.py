from collections import Counter


def process_input(filename):
    with open(filename, mode="r") as file:
        contents = [int(_.strip()) for _ in file.readlines()]
    return contents


# print(process_input("sample.txt"))


def part1(filename):
    recs = process_input(filename=filename)

    c = Counter(recs).most_common(3)
    res = 1

    for i in c:
        res *= i[0]

    print(c)

    return res


print(part1("input.txt"))


def part2(filename):
    recs = process_input(filename)

    c = Counter(recs).most_common()[:-4:-1]
    res = 1

    for i in c:
        res *= i[0]

    print(c)
    return res


print(part2("input.txt"))
