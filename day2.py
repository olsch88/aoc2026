def read_instructions(filename: str) -> str:
    with open(filename, "r") as f:
        data = f.readline()
    return data.strip()


def solve_part1(data: str) -> int:
    colors = "roygbv"
    found = False
    cur_pos = 0
    total_steps = 0
    cur_steps = 0
    for l in data:
        found = False
        while not found:
            cur_steps += 1
            cur_pos += 1
            cur_pos = cur_pos % len(colors)
            if colors[cur_pos] == l:
                total_steps += cur_steps
                cur_steps = 0
                found = True
    return total_steps


def sort_instructions(data: str) -> str:
    new_str = ""
    colors = "rvbgyo"
    for c in colors:
        count = data.count(c)
        new_str = new_str + c * count

    return new_str


def solve_part2(data: str) -> int:
    new_data = sort_instructions(data)

    return solve_part1(new_data)


def tests():
    assert solve_part1("obbvb") == 16
    assert solve_part1("roygbv") == 11
    assert solve_part1("vbgyor") == 30
    assert solve_part1("vvvvvv") == 35
    assert sort_instructions("rybryb") == "rrbbyy"
    assert sort_instructions("vrvbvg") == "rvvvbg"
    assert solve_part2("rybryb") == 32
    assert solve_part2("vrvbvg") == 33
    assert solve_part2("groovyyoyo") == 55
    assert solve_part2("roygbvroygbvroygbv") == 103


if __name__ == "__main__":
    tests()
    data = read_instructions("day2_input.txt")
    print(solve_part1(data))
    print(solve_part2(data))
