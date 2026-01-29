import marimo

__generated_with = "0.19.6"
app = marimo.App(width="medium")


@app.cell
def __():
    import marimo as mo
    mo.md("# 📐 Math Visualizer")
    return mo,


@app.cell
def __():
    import numpy as np
    import matplotlib.pyplot as plt
    return np, plt


@app.cell
def __(mo):
    function_input = mo.ui.text(
        value="x**2",
        label="Enter function (use 'x' as variable)",
        placeholder="e.g., x**2, np.sin(x), x**3 - 2*x"
    )
    function_input
    return function_input,


@app.cell
def __(mo):
    x_min = mo.ui.slider(start=-20, stop=0, step=1, value=-10, label="X Min")
    x_max = mo.ui.slider(start=0, stop=20, step=1, value=10, label="X Max")
    mo.hstack([x_min, x_max])
    return x_max, x_min


@app.cell
def __(mo):
    plot_button = mo.ui.button(label="📊 Plot Function")
    plot_button
    return plot_button,


@app.cell
def __(function_input, mo, np, plot_button, plt, x_max, x_min):
    if plot_button.value:
        try:
            _x = np.linspace(x_min.value, x_max.value, 500)
            _func = function_input.value
            _y = eval(_func)
            
            _fig, _ax = plt.subplots(figsize=(10, 6))
            _ax.plot(_x, _y, linewidth=2, color='#3498db')
            _ax.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
            _ax.axvline(x=0, color='black', linestyle='-', linewidth=0.5)
            _ax.grid(True, alpha=0.3)
            _ax.set_xlabel('x', fontsize=12)
            _ax.set_ylabel('y', fontsize=12)
            _ax.set_title(f'y = {_func}', fontsize=14, fontweight='bold')
            
            plt.tight_layout()
            
            mo.mpl.interactive(_fig)
        except Exception as e:
            mo.md(f"❌ **Error:** {str(e)}\n\nPlease check your function syntax.")
    else:
        mo.md("Click the button to plot!")
    return


@app.cell
def __(mo):
    mo.md("""
    ## 📚 Function Examples
    
    **Basic:**
    - `x**2` - Parabola
    - `x**3` - Cubic
    - `2*x + 1` - Linear
    - `x**2 - 4*x + 3` - Quadratic
    
    **Trigonometric:**
    - `np.sin(x)` - Sine wave
    - `np.cos(x)` - Cosine wave
    - `np.tan(x)` - Tangent
    - `np.sin(x) + np.cos(x)` - Combined
    
    **Exponential:**
    - `np.exp(x)` - e^x
    - `2**x` - 2^x
    - `np.log(x)` - Natural log (x > 0)
    
    **Advanced:**
    - `np.sin(x)/x` - Sinc function
    - `x**3 - 3*x**2 + 2*x` - Polynomial
    - `np.abs(x)` - Absolute value
    - `np.sqrt(x)` - Square root (x >= 0)
    """)
    return


if __name__ == "__main__":
    app.run()
