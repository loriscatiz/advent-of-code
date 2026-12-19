from collections import defaultdict


def read_input() -> list[int]:
    with open("input.txt") as f:
        l = [int(x) for x in f.readlines()]
        return l


class FirstStar:
    def solve(self):
        input = read_input()
        id_counts = defaultdict(int)
        for el in input:
            id_counts[el] += 1

        result = [x[0] for x in sorted(id_counts.items(), key=lambda x: x[1])[-3:]]
        return (result[0] * result[1] * result[2])

class SecondStar:
    def solve(self):
        input = read_input()
        id_counts = defaultdict(int)
        for el in input:
            id_counts[el] += 1

        result = [x[0] for x in sorted(id_counts.items(), key=lambda x: x[1])[:3]]
        return (result[0] * result[1] * result[2])




def main():
    print("First star")
    print(FirstStar().solve())
    print("Second star")
    print(SecondStar().solve())


if __name__ == "__main__":
    main()
