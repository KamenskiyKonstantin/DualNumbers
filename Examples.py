### DUAL NUMBER ARITHMETIC EXAMPLES:
import math

from Dual import Dual, PI, E, ZERO, I
print(Dual.CONSTANT(1)) # constant term of 1
print(Dual.VARIABLE(1)) # variable term (x) of 1, equivalent to evaluating at x=1
print(PI) # pi (const)
print(E) # e (const)
print(I) # imaginary i (const)
print(ZERO) # dual 0 (const

# operations on the dual numbers
print(Dual.VARIABLE(3).real()) # real part
print(Dual.VARIABLE(3).eps()) # infinitesimal part
print(Dual.VARIABLE(3).conjugate()) # conjugate of the dual number

print(Dual.VARIABLE(1)+Dual.CONSTANT(1)) # check that d/dx(x+1) = 1 at x=1
print(Dual.VARIABLE(1)+Dual.VARIABLE(1)) # d/dx(x+x) = 2 at x=1
print(Dual.VARIABLE(3)*Dual.CONSTANT(3)) # scalar multiplication rule, d/dx(3x)=3 at x=3
print(Dual.VARIABLE(3)*(Dual.VARIABLE(3)+Dual.CONSTANT(1))) # product rule in action for (for example) x(x+1) at x=3
print(Dual.VARIABLE(3)/Dual.VARIABLE(3)) # x/x
try:
    print(Dual.VARIABLE(0)/Dual.VARIABLE(0)) # anb example of zero division error
except:
    print('You cannot divide by zero')
print(Dual.VARIABLE(1).exp()) # exponent of x, proves to be its own derivative at x=1

print(Dual.VARIABLE(math.pi/4).cos(), ';', -Dual.VARIABLE(math.pi/4).sin()) # check that cos'(theta) = -sin(theta) at pi/4,
# compare eps part of the first number and real part of the second

# differentiating a python function, note that ranges for dual numbers themselves are not defined, n is an integer
def f(x, n):
    result = ZERO
    for i in range(n):
        result+=Dual.CONSTANT((1/5)**n)*(Dual.CONSTANT(7**n)*PI*Dual.VARIABLE(x))
    return result
print(f(1, 100))

