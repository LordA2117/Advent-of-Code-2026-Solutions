from itertools import product
from pprint import pprint
from functools import lru_cache
import re


def process_input(filename):
    """
    return the buttons as a list
    """
    with open(filename) as file:
        contents = file.read().strip()
    return contents.split(" ")


def translator(button_sequence):
    res = ""
    basic_button_int_pattern = r"\[[0-9]\]"
    multiplication_button_pattern = r"\[\*[0-9]\]"
    division_round_down_pattern = r"\[/\d\]"
    replacement_button_pattern = r"\[\d->\d\]"
    octal_button = "[oct]"
    backspace_button = "[bksp]"

    for button in button_sequence:
        if re.match(basic_button_int_pattern, button):
            s = button.replace("[", "")
            s = s.replace("]", "")
            res += s
            continue
        if re.match(multiplication_button_pattern, button):
            if res:
                s = button.replace("[*", "")
                s = s.replace("]", "")
                res = str(int(res) * int(s))
                continue
        if re.match(division_round_down_pattern, button):
            if res:
                s = button.replace("[/", "")
                s = int(s.replace("]", ""))
                res = int(res) // s
                res = str(res)
                continue
        if re.match(replacement_button_pattern, button):
            if res:
                s = button.replace("[", "")
                s = s.replace("]", "")
                s = s.split("->")
                res = res.replace(s[0], s[1])
                continue
            if res == "":
                s = button.replace("[", "")
                s = s.replace("]", "")
                s = s.split("->")
                res += s[1]
                continue

        if button == octal_button:
            if res:
                res = int(res)
                res = str(oct(res)).replace("0o", "")
                continue
        if button == backspace_button:
            res = res[:-1]
            continue

    if res != "":
        return int(res)
    else:
        return 0


@lru_cache(maxsize=None)
def recursive_translate(buttons_sequence: tuple[str, ...], res=""):
    basic_button_int_pattern = r"\[[0-9]\]"
    multiplication_button_pattern = r"\[\*[0-9]\]"
    division_round_down_pattern = r"\[/\d\]"
    replacement_button_pattern = r"\[\d->\d\]"
    octal_button = "[oct]"
    backspace_button = "[bksp]"

    if len(res) == 4:
        return int(res)

    if not buttons_sequence:
        return int(res) if res else 0

    button = buttons_sequence[0]
    if re.match(basic_button_int_pattern, button):
        s = button.replace("[", "")
        s = s.replace("]", "")
        res += s
    elif re.match(multiplication_button_pattern, button):
        if res:
            s = button.replace("[*", "")
            s = s.replace("]", "")
            res = str(int(res) * int(s))
    elif re.match(division_round_down_pattern, button):
        if res:
            s = button.replace("[/", "")
            s = int(s.replace("]", ""))
            res = int(res) // s
            res = str(res)
    elif re.match(replacement_button_pattern, button):
        if res:
            s = button.replace("[", "")
            s = s.replace("]", "")
            s = s.split("->")
            res = res.replace(s[0], s[1])
        elif res == "":
            s = button.replace("[", "")
            s = s.replace("]", "")
            s = s.split("->")
            res += s[1]
    elif button == octal_button:
        if res:
            res = int(res)
            res = str(oct(res)).replace("0o", "")
    elif button == backspace_button:
        res = res[:-1]

    return recursive_translate(buttons_sequence[1:], res)


# print(translator(["[9]", "[*9]", "[bksp]"]))


def part1(buttons):
    # Run a dfs and see what can be obtained
    nums = set()
    button_combos = list(product(buttons, repeat=3))
    # pprint(button_combos)
    for combo in button_combos:
        res = recursive_translate(combo)
        # print(f"{combo} = {res}")
        nums.add(res)

    button_combos = list(product(buttons, repeat=2))
    for combo in button_combos:
        res = recursive_translate(combo)
        # print(f"{combo} = {res}")
        nums.add(res)

    button_combos = list(product(buttons, repeat=1))
    for combo in button_combos:
        res = recursive_translate(combo)
        # print(f"{combo} = {res}")
        nums.add(res)

    # print(sorted(nums))
    return sum(nums)


buttons = process_input("input.txt")


def part2(buttons):
    nums = set()
    for i in range(1, 11):
        print(i)
        button_combos = list(product(buttons, repeat=i))
        for combo in button_combos:
            res = recursive_translate(combo)
            nums.add(res)

    return sum(nums)


print(part2(buttons))
