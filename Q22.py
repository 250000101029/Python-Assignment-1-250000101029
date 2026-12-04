a = 5
b = 5.5
c = "text"
d = [1]
e = (1,)
f = {1: 2}
g = {1}
h = None
for v in (a, b, c, d, e, f, g, h):
    print(v, "->", type(v))
