This is a dual numbers arithmetic (forward automatic differentiation) implementation and visualization in python

Authors: Jerry Huang, Konstantin Kamenskii

Demo video and a pdf explaining the approach to automatic differentiation are provided

Overview:
The package implements a class Dual that is initialized with two parts - real and infinitesimal.
It can perform arithmetic operations, exponentiation, natural logarithms on them, as well sines and cosines.

Expr class creates an expression tree which we evaluate from the bottom up\
To achieve this, each node is asked to attempt simplification. If a node is a  literal Value, it does nothing. \
If it is a function, it checks if it can evaluate immediately (if all it's parameters have been replaced with literal Values), and if so marks itself for evaluation next round.\
If it cannot evaluate, it asks it's arguments to attempt simplification first\
If a node is marked for evaluation it will immediately evaluate itself and replace itself with a literal Value in the tree (becoming a leaf)

Nodes render themselves into valid LaTeX expressions which are then rendered by the rendering system

Requirements: 
- python
- cmath library
FOR VISUALIZATION ONLY:
- matplotlib 
- numpy
- latex renderer (such that pdflatex works)
- pdftocairo package

Usage:
To compute a value of a function or expression - set up the expression starting with 
```
Dual.CONSTANT(value)
Dual.VARIABLE(value)
```
as shown in the Examples.py

To visualize step by step evaluation of a function, input your expression (as Expr composition) in InputExpr.py by replacing the expression in place, and editing the point at which to evaluate. 
Then run Visualization.py, and press enter, space or right arrow to step evaluation one layer further

Settings:
In the settings.py file you can specify:
- how many decimal places you want your answers to (they will not exceed floating point precision, and a precision too large will throw an error)
- Visualization background color
- Visualization accent color (for next step evaluation highlights)
  
Acknowledgements on AI Usage: 
- Visual rendering of LaTeX expressions into a matplotlib image was created by a generative AI model
