def divide(disp:int) -> int:
    return disp // 2

def replace_1(disp:int) -> int:
    tmp = str(disp).replace("0","1")
    return int(tmp) 

def replace_9(disp:int) -> int:
    tmp = str(disp).replace("1","9")
    return int(tmp)
    
def delete(disp:int) -> int:
    return disp // 10

def times_five(disp:int) -> int:
    return (disp << 2) + disp

def append_2(disp:int) -> int:
    return disp*10 + 2

def append_9(disp:int) -> int:
    return disp*10 + 9

def times_eight(disp:int) -> int:
    return disp << 3

def octal(disp:int) -> int:
    ans = 0
    place = 1
    while disp > 0:
        ans += (disp & 7) * place
        disp >>= 3
        place *= 10
    return ans 

buttons = {"/2":divide, "0->1":replace_1, "1->9":replace_9, "bksp":delete, "*5":times_five, "2":append_2, "9":append_9, "*8":times_eight, "oct":octal}
 
def combos_up_to_three(buttons, n=3) -> list(list(str)):
    if n == 0:
        return [[]]
    temp = [[]]
    for current in buttons:
        for p in combos(buttons, n-1):
            temp.append([current] + p)
    return temp

def combos_all(buttons) -> list(list(str)):
    if n == 0:
        return [[]]
    temp = []
    for i in range(len(buttons)):
        current = buttons[i]    

def main():
    all_combos = combos(list(buttons.keys()))
    final_ans = set()
    for combo in all_combos:
        disp = 0
        for op in combo:
            disp = buttons[op](disp)
        final_ans.add(disp)
    print(sum(final_ans))

if __name__ == "__main__":
    main()
