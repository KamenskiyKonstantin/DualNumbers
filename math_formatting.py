import math
def strip_zero_imag(z, tol=1e-12):
    if isinstance(z, complex) and math.isclose(z.imag, 0.0, abs_tol=tol):
        return z.real
    return z
def format_number(x, precision=5):
    x = strip_zero_imag(x)
    if isinstance(x, complex):
        return f"({x:.{precision}g})".replace('j', 'i')

    return f"{x:.{precision}g}"
