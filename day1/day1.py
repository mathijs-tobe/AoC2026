def dict_counts(nums : list[int]) -> dict[str, int]:
    counts = {}
    for i in nums:
        if i in counts.keys():
            counts[i] += 1
        else:
            counts[i] = 1

    return [int(x[0]) for x in sorted(counts.items(), key=lambda item: item[1])]

def part1(nums : list[int]) -> int:
    top_3 = dict_counts(nums)[-3:]
    return top_3[0] * top_3[1] * top_3[2]


def part2(nums : list[int]) -> int:
    least_3 = dict_counts(nums)[:3]
    return least_3[0] * least_3[1] * least_3[2]


if __name__ == '__main__':
    with open('day1/data.txt') as f:
        lines = [x.strip() for x in f.readlines()]

        print(f"Part 1: {part1(lines)}")
        print(f"Part 2: {part2(lines)}")