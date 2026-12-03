#! python3
# day_02_2019.py - https://adventofcode.com/2019/day/2


from intcode_computer import Intcode_Computer


def main():
    with open("input.txt", "r") as infile:
        instructions = [int(n) for n in infile.read().split(",")]

    ic1 = Intcode_Computer(instructions)
    ic1.run_instructions()
    print(ic1.intcode_output)  # 6087827

    ic2 = Intcode_Computer(instructions)
    ic2.find_noun_and_verb_that_output(19690720)
    print(100 * ic2.noun + ic2.verb)  # 5379

    return


if __name__ == "__main__":
    main()
