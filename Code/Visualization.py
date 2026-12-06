import matplotlib.pyplot as plt
import numpy as np
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
from InputExpr import EXPRESSION
import Settings
from formatting import render_latex

expression = EXPRESSION
flag = False
fig, ax = plt.subplots(figsize=(16, 12))
fig.set_facecolor(Settings.VIZ_BG)
ax.axis('off')
imagebox = OffsetImage(np.asarray(render_latex(expression.render())), zoom=0.6)
annotation = AnnotationBbox(

    imagebox,

    (0.5, 0.5),

    xycoords="axes fraction",

    frameon=False,

    box_alignment=(0.5, 0.5),

    annotation_clip=False

)

ax.add_artist(annotation)

fig.canvas.draw_idle()
def update_expr():
    global flag, expression
    if not flag:
        expression = expression.attempt_simplify()
        print(expression.render())
        flag = True
    else:
        expression = expression.attempt_simplify()
        expression = expression.attempt_simplify()
        print(expression.render())
    update_latex()
def update_latex():
    raw = expression.render()
    imagebox.set_data(render_latex(raw))

    fig.canvas.draw_idle()

def on_key_press(event):
    # Trigger on specific keys (e.g., 'enter', 'right', ' ') or remove the check for ANY key
    if event.key in ("enter", "right", " "):
        update_expr()
fig.canvas.mpl_connect("key_press_event", on_key_press)
#update_latex()
plt.show()


