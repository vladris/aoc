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


btns, nums, queue = [map_btn(btn) for btn in btns], set(), [0]

while queue:
    n = queue.pop(0)
    if n in nums:
        continue
    nums.add(n)
    for btn in btns:
        new_n = btn(n)
        if new_n < 10_000:
            queue.append(new_n)

print(sum(nums))
