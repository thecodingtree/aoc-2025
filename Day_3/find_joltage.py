def combine_list(list):
    from functools import reduce

    return int(reduce(lambda x,y: x+y, list))

def find_next_largest(l, start_idx=0, end_idx=None):
    
    if not end_idx:
        end_idx = len(l)

    new_list = l[start_idx:end_idx]

    return  new_list.index(max(l[start_idx:end_idx])) + start_idx


def find_max_joltage(batteries, num=2):

    num_places = []

    for i in range(num):

        start_idx = num_places[i-1]+1 if i >= 1 else 0
        index = find_next_largest(batteries, start_idx, len(batteries)-(num-(len(num_places)+1)))

        num_places.append(index)

    sum = 0
    for i,num in enumerate(num_places):
        tens_place = 10 ** i
        sum += int(batteries[num_places[::-1][i]]) * tens_place
        
    return sum



if __name__ == "__main__":

    from functools import reduce

    joltages = []
    max_joltage = 0
    try:
        with open('./input.txt', 'r') as file:
           banks = [line.strip() for line in file]
    except FileNotFoundError:
        print("File not found")
    except Exception as e:
        print(f"unale to read file: {e}", e)

    #print(joltages)

    for bank in banks:
        bank_max_joltage = find_max_joltage(bank, 12)

        max_joltage += bank_max_joltage
        

    print(max_joltage)