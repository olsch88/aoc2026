def read_grid(file: str) -> list[str]:
    with open(file, "r") as f:
        data = [line.strip() for line in f.readlines()]

    return data


def find_squares(grid: list[str]) -> int:
    width = len(grid[0])
    height = len(grid)
    total = 0
    for w in range(width):
        for h in range(height):
            if grid[h][w] == "#":
                total += find_squares_from_single_point(grid, h, w)
    return total


def find_squares_from_single_point(grid: list[str], start_pos_h: int, start_pos_w: int) -> int:
    width = len(grid[0])
    height = len(grid)
    count = 0
    for w in range(start_pos_w + 1, width):
        if grid[start_pos_h][w] == "#":
            dist=w-start_pos_w
            try:
                if grid[start_pos_h+dist][start_pos_w] == "#":                
                    if grid[start_pos_h+dist][w] == "#":
                        count+=1
            except IndexError: # outside of the map
                continue

    return count


def tests():
    assert find_squares(read_grid("day3_sample1.txt")) == 1
    assert find_squares(read_grid("day3_sample4.txt")) == 30


if __name__ == "__main__":
    tests()
    forest = read_grid("day3_input.txt")
    print(find_squares(forest))
