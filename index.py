import matplotlib.pyplot as plt
from typing import Callable, cast

LotkaFunc = Callable[[float, list[float]], list[float]]

class Euler():
    def __init__(self, a, b, c, d, T, h, ua) -> None:
        self.f: LotkaFunc | None = None
        self.a = a
        self.b = b
        self.c = c
        self.d = d
        # Sluttid
        self.T = T
        # tidssteget
        self.h = h
        self.ua = ua

    def create_lotka_func(self):
        # Lotka-Volterra system
        self.f = lambda t, u: [
            # u[0] = x(t) and u[1] = y(t)
            u[0] * (self.a - (self.b * u[1])),
            -u[1] * (self.c - (self.d * u[0]))
        ]

    def explicit_euler(self):
        k = 0
        t=[0]
        U=[self.ua]

        if self.f == None:
            return cast(list[float], t), cast(list[list[float]], U)

        while t[k] < self.T:          
            k += 1  
            fk = self.f(t[k-1],U[k-1])
            t.append(t[k-1] + self.h)
            U.append([U[k-1][i] + self.h * fk[i] for i in range(len(fk))])

        return cast(list[float], t), cast(list[list[float]], U)

    def render(self, intervall: list[float], U: list[list[float]]):
        fig, ax = plt.subplots()

        x = [u[0] for u in U]
        y = [u[1] for u in U]
        
        ax.plot(intervall, x, linestyle="-", color="orange", label="x(t)") 
        ax.plot(intervall, y, linestyle="-", color="blue", label="y(t)") 

        ax.legend(loc="upper right")
        ax.set_xlabel("t", fontsize=12) 
        ax.set_ylabel("x(t), y(t)", fontsize=12)
        ax.set_title(f"Attributes: a={self.a}, b={self.b}, c={self.c}, d={self.d}, T={self.T}, h={self.h}")

        plt.show()

    def render_phase(self, U: list[list[float]]):
        fig, ax = plt.subplots()
        
        x = [u[0] for u in U]
        y = [u[1] for u in U]
        
        ax.plot(x, y, linestyle="-", color="orange") 

        ax.set_xlabel("x(t)", fontsize=12) 
        ax.set_ylabel("y(t)", fontsize=12)
        ax.set_title(f"Attributes: a={self.a}, b={self.b}, c={self.c}, d={self.d}, T={self.T}, h={self.h}")

        plt.show()

# Begynnelsevillkor, en start med 30 bytesdjur och 5 rovdjur 
initial_conditions = [30, 5]

test1 = Euler(1, 0.07, 10, 0.4, 10, 0.0001, initial_conditions)
test1.create_lotka_func()
[t1, U1] =  test1.explicit_euler()
test1.render(t1, U1)

# b) Tester för olika tidssteg med plotter för fasporträtt
test2 = Euler(1, 0.07, 10, 0.4, 10, 0.0001, initial_conditions)
test2.create_lotka_func()

test3 = Euler(1, 0.07, 10, 0.4, 10, 0.01, initial_conditions)
test3.create_lotka_func()

test4 = Euler(1, 0.07, 10, 0.4, 10, 0.05, initial_conditions)
test4.create_lotka_func()

test5 = Euler(1, 0.07, 10, 0.4, 10, 0.06, initial_conditions)
test5.create_lotka_func()

# Lista som kommer innehålla alla tester (t, U)
tests = [test2.explicit_euler(), test3.explicit_euler(), test4.explicit_euler(), test5.explicit_euler()]

def multi_render(tests: list[tuple[list[float], list[list[float]]]]):
    fig, ax = plt.subplots(nrows=2, ncols=2, figsize=(18, 6))

    titles = [
        "Attributes: a=1, b=0.07, c=10, d=0.4, T=10, h=0.0001",
        "Attributes: a=1, b=0.07, c=10, d=0.4, T=10, h=0.01",
        "Attributes: a=1, b=0.07, c=10, d=0.4, T=10, h=0.05",
        "Attributes: a=1, b=0.07, c=10, d=0.4, T=10, h=0.06",
    ]

    for i, test in enumerate(tests):
        intervall, U = test
        
        x = [u[0] for u in U]
        y = [u[1] for u in U]

        if i <= 1:        
            ax[0, i].plot(x, y, linestyle="-", color="blue") 
            ax[0, i].set_xlabel("x(t)", fontsize=12) 
            ax[0, i].set_ylabel("y(t)", fontsize=12)
            ax[0, i].set_title(titles[i])
        else:
            ax[1, i - 2].plot(x, y, linestyle="-", color="blue") 
            ax[1, i - 2].set_xlabel("x(t)", fontsize=12) 
            ax[1, i - 2].set_ylabel("y(t)", fontsize=12)
            ax[1, i - 2].set_title(titles[i])

    plt.show()

multi_render(tests)

test6 = Euler(1, 0.07, 10, 0.4, 1000, 0.0001, initial_conditions)
test6.create_lotka_func()
[t6, U6] = test6.explicit_euler()
test6.render_phase(U6)

# c) Tester för jämviktspunkter

initial_conditions7 = [0.01,0.01]
test7 = Euler(1, 1, 1, 1, 10, 0.0001, initial_conditions7)
test7.create_lotka_func()
[t7, U7] = test7.explicit_euler()
test7.render(t7, U7)
test7.render_phase(U7)

initial_conditions8 = [0.99,1.01]
test8 = Euler(1, 1, 1, 1, 10, 0.0001, initial_conditions8)
test8.create_lotka_func()
[t8, U8] = test8.explicit_euler()
test8.render(t8, U8)
test8.render_phase(U8)