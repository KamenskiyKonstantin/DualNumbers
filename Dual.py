from math import e, pi, cos, sin
from cmath import log
from math_formatting import format_number
from Settings import DEC_PLACES

# def log(x):
#     if x > 0:
#         return pos_log(x)
#     elif x < 0:
#         return (0+1j)*pi + pos_log(-x)
#     else:
#         raise ValueError("Cannot log 0")


class Dual:

    def __init__(self, real, epsilon):
        self.REAL = real
        self.EPSILON = epsilon

    def __str__(self):
        if isinstance(self.eps(), complex):
            merge = '+'
        else:
            merge = '+' if self.eps() >= 0 else '-'

        return f'{format_number(self.real(), DEC_PLACES)} {merge} {format_number(abs(self.eps()), DEC_PLACES)}ε'

    @staticmethod
    def CONSTANT(x):
        return Dual(x, 0)

    @staticmethod
    def VARIABLE(x):
        return Dual(x, 1)

    def real(self):
        return self.REAL

    def eps(self):
        return self.EPSILON

    def __neg__(self):
        return Dual(-self.real(), -self.eps())
    def __add__(self, other):
        return Dual(self.real()+other.real(), self.eps()+other.eps())

    def __sub__(self, other):
        return Dual(self.real()-other.real(), self.eps()-other.eps())

    def __mul__(self, other):
        return Dual(self.real()*other.real(), self.real()*other.eps()+other.real()*self.eps())

    def conjugate(self):
        return Dual(self.real(), -self.eps())

    def __truediv__(self, other):
        if other.real() == 0:
            raise ZeroDivisionError("Real part must be non-zero")
        numerator = self.__mul__(other.conjugate())
        return Dual(numerator.real()/(other.real()**2), numerator.eps()/(other.real()**2))

    def exp(self):
        return Dual(e**self.real(), self.eps()*(e**self.real()))

    def log(self):
        return Dual(log(self.real()), self.eps()/self.real())

    def __pow__(self, power, modulo=None):
        if self.real() == 0:
            if self.eps() == 0:
                if power.real()!=0 or power.eps()!=0:
                    return Dual(0, 0)
                else:
                    raise ValueError(f"Undefined expr: 0^0")
            else:
                if power.eps() != 0:
                    raise ValueError(f"Undefined power: {power}")
                else:
                    if power.real() == 1:
                        return Dual(0, 1)
                    elif power.real() >= 2:
                        return Dual(0, 0)
                    else:
                        raise ValueError(f"Undefined power: {power}")
        e_power = power.__mul__(self.log())
        return e_power.exp()

    def exp_cos(self):
        return (E**(self*I)+E**(self*(-I)))/(Dual.CONSTANT(2))
    def cos(self):
        return Dual(cos(self.real()), self.eps()*(-sin(self.real())))

    def sin(self):
        return Dual(sin(self.real()), self.eps() * (cos(self.real())))
    def exp_sin(self):
        return (E ** (self * I) - E ** (self * (-I))) / (Dual.CONSTANT(2)*I)

I = Dual.CONSTANT(0+1j)
E = Dual.CONSTANT(e)
PI = Dual.CONSTANT(pi)
ZERO = Dual.CONSTANT(0)

def f(d):
    result = ZERO
    for n in range(100):
        result+=Dual.CONSTANT((1/5)**n)*(Dual.CONSTANT(7**n)*PI*d).cos()

    return result

print(Dual.VARIABLE(0)**Dual.CONSTANT(1))