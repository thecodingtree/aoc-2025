def is_repeating_twice(num):

    if num <= 10:
        return False

    str_num = str(num)
    str_len = len(str_num)

    if str_len % 2 != 0:
        return False

    mid = str_len // 2

    str_1 = str_num[:mid]
    str_2 = str_num[mid:]

    return str_1 + str_2 == str_2 + str_1

def is_repeating(num):

    # Any number less than or equal to 10 can't be repeating
    if num <= 10:
        return False
    
    # if number is between 11 and 99 then it can ONLY repeat twice
    if num < 100:
        return is_repeating_twice(num)
    
    str_num = str(num)
    str_len = len(str_num)
    
    # we know string is at least 3 characters long
    ptr = 2

    while ptr < str_len:

        substr = str_num[0:ptr]
        remaining = str_num[ptr:]

        if substr + remaining == remaining + substr:
            return True
        
        ptr += 1
        
    return False
    

def find_repeating_numbers(num_range):

    repeating_nums = []

    start = int(num_range.split('-')[0])
    end = int(num_range.split('-')[1])

    print(f"start: {start} end: {end}")

    for num in range(start, end+1):
        # PART 1
        # if is_repeating_twice(num):
        #     repeating_nums.append(num)
        # PART 2
        if is_repeating(num):
            repeating_nums.append(num)
    return repeating_nums


if __name__ == "__main__":

    from functools import reduce

    #print(is_repeating(99))

    ranges = []
    sum = 0
    try:
        with open('./input.txt', 'r') as file:
           ranges = file.readline().split(',')
    except FileNotFoundError:
        print("File not found")
    except Exception as e:
        print(f"unale to read file: {e}", e)

    for r in ranges:
        repeating = find_repeating_numbers(r)

        if len(repeating) > 0:
            sum += reduce(lambda x,y: x+y, repeating)

    print(sum)