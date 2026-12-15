import itertools

line = "".join(open("input").read().split("\n"))

def valid(chunks):
    for i in range(len(chunks[0])):
        c = "?"
        for chunk in chunks:
            if i >= len(chunk):
                continue
            if c == "?" and chunk[i] != "?":
                c = chunk[i]
            elif c != "?" and chunk[i] != "?" and c != chunk[i]:
                return False
    return True


result = 0
for l in range(1, len(line) + 1):
    chunks = [line[i:i+l] for i in range(0, len(line), l)]
    if valid(chunks):
        result = l
        break

print(result)
