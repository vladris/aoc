from itertools import product

btns = [btn[1:-1] for btn in open("input").readline().split(" ")]

def map_btn(btn):
    if len(btn) == 1:
        return lambda x: int(btn) if x == 0 else int(str(x) + btn)
    if btn[0] == "*":
        return lambda x: x * int(btn[1:])
    if btn[0] == "/":
        return lambda x: x // int(btn[1:])
    if "->" in btn:
        return lambda x: int(str(x).replace(btn[0], btn[3]))
    if btn == "oct":
        return lambda x: int(oct(x)[2:])
    if btn == "bksp":
        return lambda x: int(str(x)[:-1]) if len(str(x)) > 1 else 0


btns, nums = [map_btn(btn) for btn in btns], set()

for btn in btns:
    nums.add(btn(0))

for btn1, btn2 in product(btns, repeat=2):
    nums.add(btn2(btn1(0)))

for btn1, btn2, btn3 in product(btns, repeat=3):
    nums.add(btn3(btn2(btn1(0))))

print(sum(nums))
