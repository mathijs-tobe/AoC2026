def map_col(c: chr) -> int:
    m = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
    return m[c]

def part1(program : list[int]) -> int:
    # Program starts at an r
    curr_i, dist = 0, 0

    for s in program:
        if (s - curr_i) != 0:
            dist += (s - curr_i) % 6
        else:
            dist += 6
        curr_i = s

    return dist

def part2(program : list[int]) -> int:
    # Rearrange to be r first, then order the list descendingly
    optimal = [r for r in program if r == 0] + sorted([not_r for not_r in program_to_int if not_r != 0])[::-1]

    return part1(optimal)



if __name__ == '__main__':
    with open('day2/data.txt') as f:
        chars = list(f.readlines()[0].strip())

        # print(chars)
        program_to_int = [map_col(x) for x in chars]

        print(f"Part 1: {part1(program_to_int)}")
        print(f"Part 2: {part2(program_to_int)}")