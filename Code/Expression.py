from Dual import Dual, E, PI, ZERO, I
from Settings import Active_color

class Expr:
    def __init__(self):
        self.marked = False


class Value(Expr):
    def __init__(self, d: Dual):
        super().__init__()
        self.d = d

    def eval(self):
        return self.d

    def attempt_simplify(self):
        return self
    def render(self):
        return f'({str(self.d)[:-1]}\\epsilon)'

class BinaryOperator(Expr):
    def __init__(self, A: Expr, B:Expr):
        super().__init__()
        self.A = A
        self.B = B

    def attempt_simplify(self):
        if not self.marked:
            if isinstance(self.A, Value) and isinstance(self.B, Value):
                self.marked = True
                return self
            else:
                self.A = self.A.attempt_simplify()
                self.B = self.B.attempt_simplify()
                return self
        else:
            #print('Evaluating')
            return Value(self.eval())


class Add(BinaryOperator):

    def eval(self):
        return self.A.eval() +self.B.eval()

    def render(self):

        result = f'{self.A.render()}+{self.B.render()}'
        if self.marked:
            result = f'\\textcolor{Active_color}{{{result}}}'
        return result


class Subtract(BinaryOperator):

    def eval(self):
        return self.A.eval() -self.B.eval()

    def render(self):
        result = f'{self.A.render()}-{self.B.render()}'
        if self.marked:
            result = f'\\textcolor{Active_color}{{{result}}}'
        return result

class Multiply(BinaryOperator):


    def eval(self):
        return self.A.eval() * self.B.eval()

    def render(self):
        flagA= isinstance(self.A, Add) or isinstance(self.A, Subtract)
        flagB = isinstance(self.B, Add) or isinstance(self.B, Subtract)
        result = f'{'(' if flagA else''}{self.A.render()}{')' if flagA else''}\\cdot{'(' if flagB else''}{self.B.render()}{')' if flagB else''}'
        if self.marked:
            result = f'\\textcolor{Active_color}{{{result}}}'
        return result

class Divide(BinaryOperator):
    def eval(self):
        return self.A.eval() / self.B.eval()

    def render(self):
        result = f'\\frac{{{self.A.render()}}}{{{self.B.render()}}}'
        if self.marked:
            result = f'\\textcolor{Active_color}{{{result}}}'
        return result

class Power(BinaryOperator):
    def eval(self):
        return self.A.eval() ** self.B.eval()

    def render(self):
        flagA= isinstance(self.A, Add) or isinstance(self.A, Subtract)
        flagB = isinstance(self.B, Add) or isinstance(self.B, Subtract)
        result = f'{{{'(' if flagA else''}{self.A.render()}{')' if flagA else''}}}^{{{'(' if flagB else''}{self.B.render()}{')' if flagB else''}}}'
        if self.marked:
            result = f'\\textcolor{Active_color}{{{result}}}'
        return result

class UnaryFunction(Expr):
    def __init__(self, A: Expr):
        super().__init__()
        self.A = A

    def attempt_simplify(self):
        if not self.marked:
            if isinstance(self.A, Value):
                self.marked = True
                return self
            else:
                self.A = self.A.attempt_simplify()
                return self
        else:
            #print('Evaluating')
            return Value(self.eval())

class Exp(UnaryFunction):
    def eval(self):
        return self.A.eval().exp()
    def render(self):
        flagA = isinstance(self.A, Add) or isinstance(self.A, Subtract)
        result = f'e^{{{'(' if flagA else''}{self.A.render()}{')' if flagA else''}}}'
        if self.marked:
            result = f'\\textcolor{Active_color}{{{result}}}'
        return result

class Sin(UnaryFunction):
    def eval(self):
        return self.A.eval().exp_sin()
    def render(self):
        result = f'\\sin({self.A.render()})'
        if self.marked:
            result = f'\\textcolor{Active_color}{{{result}}}'
        return result

class Cos(UnaryFunction):
    def eval(self):
        return self.A.eval().exp_cos()
    def render(self):
        result = f'\\cos({self.A.render()})'
        if self.marked:
            result = f'\\textcolor{Active_color}{{{result}}}'
        return result


class Log(UnaryFunction):
    def eval(self):
        return self.A.eval().log()

    def render(self):
        result = f'\\ln({self.A.render()})'
        if self.marked:
            result = f'\\textcolor{Active_color}{{{result}}}'
        return result








