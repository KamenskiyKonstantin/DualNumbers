
from Expression import *
point = 1 # evaluation target
X = Value(Dual.VARIABLE(point))
EXPRESSION = Log(Sin(Exp(
    Divide(
        Add(Power(X, Value(Dual.CONSTANT(2))), Power(X, Value(Dual.CONSTANT(3)))),
        Multiply(Multiply(Value(Dual.CONSTANT(4)), Value(PI)), X)))))

