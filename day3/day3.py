def part1(treemap : list[list[int]]) -> int:
    # num_sqrs = 0
    # For each tree position (x, y) (1 in the treemap):
    #   For each i in [1:min(horizontal_limit, vertical_limit)]
    #       if (x + i, y) == 1
    #           if (x, y + i) == 1
    #               if (x + i, y + i) == 1:
    #                   num_sqrs += 1
    num_sqrs = 0

    max_y = len(treemap)
    max_x = len(treemap[0])

    for y in range(0, max_y):
        for x in range(0, max_x):
             if treemap[y][x] == 1:
                for i in range(1, min(max_x - x, max_y - y)):
                    if treemap[y][x + i] == 1:
                        if treemap[y + i][x] == 1:
                            if treemap[y + i][x + i] == 1:
                                num_sqrs += 1
                                # print(f"Found a square at {y, x} at distance {i}")

    return num_sqrs


def part2():
    pass


if __name__ == '__main__':
    with open('day3/data.txt') as f:
        lines = [x.strip() for x in f.readlines()]

        grid = [[0 if n == '.' else 1 for n in list(x)] for x in lines]

        print(f"Part 1: {part1(grid)}")
        # print(f"Part 2: {part2(grid}")