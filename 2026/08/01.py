seed, start, length = open("input").read().split("\n")
seed = seed.split(":")[1].strip()
start = int(start.split(":")[1].strip())
length = int(length.split(":")[1].strip())

s, step = seed, 1
while len(s) < start + length:
    s += "".join(reversed(s[step-1:2*step-1]))
    step += 1

print(s[start-1:start+length-1])
