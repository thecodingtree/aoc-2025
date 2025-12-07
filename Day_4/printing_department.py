
def num_adjacent_rolls(locations, loc, check_char):

    num = 0

    col = loc[0]
    row = loc[1]

    left_bounds = top_bounds = 0
    right_bounds = len(locations)-1
    bot_bounds = len(locations[0])-1

    # check up
    if row > top_bounds:
        if locations[row-1][col] == check_char:
            # print("found up")
            num += 1

        # check right/up diag
        if col < right_bounds and locations[row-1][col+1] == check_char:
            # print("found right/up")
            num += 1

    # check right
    if col < right_bounds:
        if locations[row][col+1] == check_char:
            # print("found right")
            num += 1

        # check right/down diag
        if row < bot_bounds and locations[row+1][col+1] == check_char:
            # print("found right/down")
            num += 1

    # check down
    if row < bot_bounds:
        if locations[row+1][col] == check_char:
            # print("found down")
            num += 1

        # check left/down diag
        if col < left_bounds and locations[row+1][col-1] == check_char:
            # print("found left/down")
            num += 1

    # check left
    if col > 0:
        if locations[row][col-1] == check_char:
            # print("found left")
            num += 1

        # check left/down diag
        if row < bot_bounds and locations[row+1][col-1] == check_char:
            # print("found left/down")
            num += 1

        # check left/up diag
        if row > 0 and locations[row-1][col-1] == check_char:
            # print("found left/up")
            num += 1

    return num


def paper_towels_to_remove(locations):
    PAPER_CHAR = '@'
    MAX_ADJ = 4
    to_be_removed = []

    for r in range(len(locations)):
        for c in range(len(locations[0])):
            if locations[r][c] == PAPER_CHAR:
                num_adj = num_adjacent_rolls(locations, (c, r), PAPER_CHAR)
                if num_adj < MAX_ADJ:
                    to_be_removed.append((c, r))

    return to_be_removed


if __name__ == "__main__":

    from functools import reduce

    paper_loc = []

    try:
        with open('./input.txt', 'r') as file:
            paper_loc = [list(line.strip()) for line in file]
    except FileNotFoundError:
        print("File not found")
    except Exception as e:
        print(f"unale to read file: {e}", e)

    # test_input = input("Enter location test (col row): ")

    # to_test = (int(test_input.split(" ")[0]), int(test_input.split(" ")[1]))

    # paper_loc[to_test[1]][to_test[0]] = 'X'

    # for l in paper_loc:
    #     print(l)

    # print(num_adjacent_rolls(paper_loc, to_test, '@'))

    # repeat removing towels until non left to be removed
    total_removed = 0
    to_remove = paper_towels_to_remove(paper_loc)
    while len(to_remove) > 0:
        total_removed += len(to_remove)

        for loc in to_remove:
            paper_loc[loc[1]][loc[0]] = 'x'

        to_remove = paper_towels_to_remove(paper_loc)

    print(total_removed)
