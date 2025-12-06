
def count_rotations(contents, start_pos):
    MAX_ROTATIONS = 100

    cur_pos = start_pos
    zero_count = 0

    for c in contents:
        
        # If rotations is more than 100 (MAX_ROTATIONS) then we only need the last two digits since the dial will just be spun multiple times
        if len(c) > len(str(MAX_ROTATIONS)): # Direction plus at most two digits
            rotations = int(c[len(c)-2:])
        else:
            rotations = int(c[1:])

        if c[0] == 'L':
            rotations = rotations * -1

        print(f"c: {c} cur_pos: {cur_pos} rotations: {rotations}")


        new_pos = cur_pos + rotations

        if new_pos >= MAX_ROTATIONS:
            new_pos = new_pos - MAX_ROTATIONS
        elif new_pos < 0:
            new_pos = new_pos + MAX_ROTATIONS


        if new_pos == 0:
            zero_count += 1

        cur_pos = new_pos

    return zero_count

def count_rotations_method_0x434C49434B(contents, start_pos):
    MAX_ROTATIONS = 100

    cur_pos = start_pos
    zero_count = 0

    for c in contents:
        rotations = int(c[1:])
        turn_left = c[0] == 'L' 

        if rotations > MAX_ROTATIONS:
            zero_count += rotations // MAX_ROTATIONS
            rotations = rotations % MAX_ROTATIONS
            
        if turn_left:
            rotations = rotations * -1

        new_pos = cur_pos + rotations

        if new_pos == 0:
            zero_count += 1
        elif new_pos < 0 and cur_pos > 0:
            zero_count += 1
        elif new_pos >= MAX_ROTATIONS:
            zero_count += 1

        if new_pos >= MAX_ROTATIONS:
            new_pos = new_pos - MAX_ROTATIONS
        elif new_pos < 0:
            new_pos = new_pos + MAX_ROTATIONS

        print(f"c: {c} cur_pos: {cur_pos} new_pos: {new_pos} rotations: {rotations} zero_count: {zero_count}")
        cur_pos = new_pos

    return zero_count


if __name__ == "__main__":

    contents = []
    try:
        with open('./input.txt', 'r') as file:
           contents = [i.strip() for i in file]
    except FileNotFoundError:
        print("File not found")
    except Exception as e:
        print(f"unale to read file: {e}", e)

    print(contents)


    #password = count_rotations(contents, 50)
    password = count_rotations_method_0x434C49434B(contents, 50)

    print(password)