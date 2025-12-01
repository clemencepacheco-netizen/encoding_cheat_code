def encode(solutions: list[int]) -> list[int]:
    code = [0] * 10
    # Don't change anything above this line
    # ==========================

    # TODO Add your solution here.
    """This function splits the original solutions into five quarters of 4 indices each. 
    The parity bit of each quarter is calculated and stored in code, alongside the value of the 
    last index of each quarter. e.g., a quarter with value 0100 would be coded as 1,0 where 1= the parity bit 
    and 0 = the value of the last index. 
    """
    # split the solutions into 5 quadruples
    quadruples = [solutions[i:i + 4] for i in range(0, len(solutions), 4)]
    i = 0
    # for each quadruple created, encode its parity and the value of its last index
    for q in quadruples:
        code[i] = q[0] ^ q[1] ^ q[2] ^ q[3] # parity bit remains the same despite special cases
        # handling special cases 
        match q:
            case [1,1,1,1] | [0,0,0,1]:
                code[i+1] = 0 # swap data bit 
            case [1,1,1,0] | [0,0,0,0]:
                code[i+1] = 1 # swap data bit
            # if no special case, data bit remains same as the value of last index
            case _:
                code[i+1] = q[3] 
        i+=2
    # ==========================
    # Don't change anything below this line
    return code

def decode(message: list[int]) -> list[int]:    
    solutions = [0] * 20
    # Don't change anything above this line
    # ==========================

    # TODO Add your solution here.
    """This function takes the encoded message and evalues it in pairs. Each pair represents information on 4 answers 
    from the original solutions. the first index of the pair is the parity bit, and the second is the value of 
    the quadruple's last index. From this information, the function is able to reconstruct the solutions based on predetermined guesses
    made to maximise correctness."""  
    a = 0 
    for i in range (0, 9, 2):
        match message[i]: # look at parity bit first
            case 0: # and data bit second
                match message[i+1]:
                    case 0:
                        solutions[a:a+4] = [1, 1, 1, 0]
                    case 1:
                        solutions[a:a+4] = [0, 0, 0, 1]
            case 1: #repeat process if for both binary values
                match message[i+1]:
                    case 0:
                        solutions[a:a+4] = [0, 0, 0, 0]
                    case 1:
                        solutions[a:a+4] = [1, 1, 1, 1]
        a += 4 # increment to fill all indices of solutions[]
    # ==========================
    # Don't change anything below this line
    return solutions
