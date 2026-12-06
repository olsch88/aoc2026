def read_numbers(filename: str) -> list[int]:
    with open(filename, "r") as f:
        data = f.readlines()
    numbers = [int(line.strip()) for line in data]
    return numbers


def count_numbers(numbers: list[int]) -> dict[int, int]:
    counter = dict()
    for num in numbers:
        counter[num] = counter.get(num, 0) + 1
    return counter


def solve_part1(number: list[int]) -> int:
    counter = count_numbers(number)
    total = 1
    sorted_counter = dict()
    count = 0
    for key in sorted(counter, key=counter.get, reverse=True):  # type: ignore
        if count == 3:
            break
        total = total * key
        count += 1
    return total


def solve_part2(number: list[int]) -> int:
    counter = count_numbers(number)
    total = 1
    sorted_counter = dict()
    count = 0
    for key in sorted(counter, key=counter.get, reverse=False):  # type: ignore
        if count == 3:
            break
        total = total * key
        count += 1
    return total


if __name__ == "__main__":
    data = read_numbers("day1_input.txt")
    print(solve_part1(data))
    print(solve_part2(data))
