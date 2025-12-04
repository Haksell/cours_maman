from matplotlib import pyplot as plt


def u(limit):
    a = []
    u = 0
    for _ in range(limit):
        a.append(u)
        u = (1 + u**2) / 2
    return a


N = 50

x = range(N)
y = u(N)
plt.scatter(x, y)
plt.show()
