import streamlit as st
import math
import pandas as pd

st.set_page_config(page_title="ZOF Finder", page_icon="🔍", layout="wide")

def parse_equation(eq_str, x_val):
    """Safely evaluate mathematical expression"""
    try:
        eq_str = eq_str.replace('^', '**')
        eq_str = eq_str.replace('x', str(x_val))
        allowed_names = {
            'sin': math.sin, 'cos': math.cos, 'tan': math.tan,
            'exp': math.exp, 'log': math.log, 'sqrt': math.sqrt,
            'pi': math.pi, 'e': math.e
        }
        return eval(eq_str, {"__builtins__": {}}, allowed_names)
    except:
        return None

def derivative(func_str, x_val, h=1e-7):
    """Numerical derivative"""
    return (parse_equation(func_str, x_val + h) - parse_equation(func_str, x_val - h)) / (2 * h)

def bisection_method(func_str, a, b, tol, max_iter):
    iterations = []
    for i in range(max_iter):
        c = (a + b) / 2
        fc = parse_equation(func_str, c)
        fa = parse_equation(func_str, a)
        error = abs(b - a) / 2
        
        iterations.append({
            'Iteration': i+1,
            'a': f"{a:.8f}",
            'b': f"{b:.8f}",
            'c': f"{c:.8f}",
            'f(c)': f"{fc:.8f}",
            'Error': f"{error:.8e}"
        })
        
        if error < tol or abs(fc) < tol:
            return c, error, i+1, iterations
        
        if fa * fc < 0:
            b = c
        else:
            a = c
    
    return c, error, max_iter, iterations

def regula_falsi_method(func_str, a, b, tol, max_iter):
    iterations = []
    c_old = a
    
    for i in range(max_iter):
        fa = parse_equation(func_str, a)
        fb = parse_equation(func_str, b)
        c = (a * fb - b * fa) / (fb - fa)
        fc = parse_equation(func_str, c)
        error = abs(c - c_old) if i > 0 else abs(b - a)
        
        iterations.append({
            'Iteration': i+1,
            'a': f"{a:.8f}",
            'b': f"{b:.8f}",
            'c': f"{c:.8f}",
            'f(c)': f"{fc:.8f}",
            'Error': f"{error:.8e}"
        })
        
        if error < tol or abs(fc) < tol:
            return c, error, i+1, iterations
        
        if fa * fc < 0:
            b = c
        else:
            a = c
        
        c_old = c
    
    return c, error, max_iter, iterations

def secant_method(func_str, x0, x1, tol, max_iter):
    iterations = []
    
    for i in range(max_iter):
        f0 = parse_equation(func_str, x0)
        f1 = parse_equation(func_str, x1)
        
        if abs(f1 - f0) < 1e-12:
            st.error("Division by zero encountered!")
            break
        
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        f2 = parse_equation(func_str, x2)
        error = abs(x2 - x1)
        
        iterations.append({
            'Iteration': i+1,
            'x0': f"{x0:.8f}",
            'x1': f"{x1:.8f}",
            'x2': f"{x2:.8f}",
            'f(x2)': f"{f2:.8f}",
            'Error': f"{error:.8e}"
        })
        
        if error < tol or abs(f2) < tol:
            return x2, error, i+1, iterations
        
        x0, x1 = x1, x2
    
    return x2, error, max_iter, iterations

def newton_raphson_method(func_str, x0, tol, max_iter):
    iterations = []
    x = x0
    
    for i in range(max_iter):
        fx = parse_equation(func_str, x)
        dfx = derivative(func_str, x)
        
        if abs(dfx) < 1e-12:
            st.error("Derivative too small!")
            break
        
        x_new = x - fx / dfx
        error = abs(x_new - x)
        
        iterations.append({
            'Iteration': i+1,
            'x': f"{x:.8f}",
            'f(x)': f"{fx:.8f}",
            "f'(x)": f"{dfx:.8f}",
            'x_new': f"{x_new:.8f}",
            'Error': f"{error:.8e}"
        })
        
        if error < tol or abs(fx) < tol:
            return x_new, error, i+1, iterations
        
        x = x_new
    
    return x, error, max_iter, iterations

def fixed_point_iteration(func_str, x0, tol, max_iter):
    iterations = []
    x = x0
    
    for i in range(max_iter):
        g_x = parse_equation(func_str, x)
        error = abs(g_x - x)
        
        iterations.append({
            'Iteration': i+1,
            'x': f"{x:.8f}",
            'g(x)': f"{g_x:.8f}",
            'Error': f"{error:.8e}"
        })
        
        if error < tol:
            return g_x, error, i+1, iterations
        
        x = g_x
    
    return x, error, max_iter, iterations

def modified_secant_method(func_str, x0, delta, tol, max_iter):
    iterations = []
    x = x0
    
    for i in range(max_iter):
        fx = parse_equation(func_str, x)
        fx_delta = parse_equation(func_str, x + delta * x)
        
        if abs(fx_delta - fx) < 1e-12:
            st.error("Division by zero encountered!")
            break
        
        x_new = x - fx * (delta * x) / (fx_delta - fx)
        error = abs(x_new - x)
        
        iterations.append({
            'Iteration': i+1,
            'x': f"{x:.8f}",
            'f(x)': f"{fx:.8f}",
            'f(x+δx)': f"{fx_delta:.8f}",
            'x_new': f"{x_new:.8f}",
            'Error': f"{error:.8e}"
        })
        
        if error < tol or abs(fx) < tol:
            return x_new, error, i+1, iterations
        
        x = x_new
    
    return x, error, max_iter, iterations

# Main App
st.title("🔍 Zero of Function (ZOF) Finder")
st.markdown("Find roots of nonlinear equations using numerical methods")

st.sidebar.header("Configuration")

method = st.sidebar.selectbox(
    "Select Method",
    [
        "Bisection Method",
        "Regula Falsi Method",
        "Secant Method",
        "Newton-Raphson Method",
        "Fixed Point Iteration",
        "Modified Secant Method"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("**Supported Functions:**")
st.sidebar.markdown("- Basic: +, -, *, /, ** (or ^)")
st.sidebar.markdown("- Functions: sin, cos, tan, exp, log, sqrt")
st.sidebar.markdown("- Constants: pi, e")

col1, col2 = st.columns([2, 1])

with col1:
    if method == "Fixed Point Iteration":
        func_input = st.text_input("Enter g(x) where x = g(x)", value="(x**3 - 2)**(1/3)")
    else:
        func_input = st.text_input("Enter equation f(x)", value="x**3 - x - 2")

with col2:
    max_iter = st.number_input("Max Iterations", min_value=1, max_value=1000, value=50)

col3, col4 = st.columns(2)

with col3:
    tol = st.number_input("Tolerance", min_value=1e-15, max_value=1.0, value=1e-6, format="%.2e")

with col4:
    if method in ["Bisection Method", "Regula Falsi Method"]:
        st.markdown("**Interval Method**")
    elif method in ["Secant Method"]:
        st.markdown("**Two Initial Guesses**")
    else:
        st.markdown("**Single Initial Guess**")

# Method-specific inputs
if method in ["Bisection Method", "Regula Falsi Method"]:
    col5, col6 = st.columns(2)
    with col5:
        a = st.number_input("Lower bound (a)", value=1.0)
    with col6:
        b = st.number_input("Upper bound (b)", value=2.0)

elif method == "Secant Method":
    col5, col6 = st.columns(2)
    with col5:
        x0 = st.number_input("First guess (x0)", value=1.0)
    with col6:
        x1 = st.number_input("Second guess (x1)", value=2.0)

elif method == "Modified Secant Method":
    col5, col6 = st.columns(2)
    with col5:
        x0 = st.number_input("Initial guess (x0)", value=1.0)
    with col6:
        delta = st.number_input("Delta (δ)", value=0.01, format="%.4f")

else:
    x0 = st.number_input("Initial guess (x0)", value=1.0)

if st.button("🚀 Find Root", type="primary"):
    try:
        result = None
        
        if method == "Bisection Method":
            result = bisection_method(func_input, a, b, tol, max_iter)
        elif method == "Regula Falsi Method":
            result = regula_falsi_method(func_input, a, b, tol, max_iter)
        elif method == "Secant Method":
            result = secant_method(func_input, x0, x1, tol, max_iter)
        elif method == "Newton-Raphson Method":
            result = newton_raphson_method(func_input, x0, tol, max_iter)
        elif method == "Fixed Point Iteration":
            result = fixed_point_iteration(func_input, x0, tol, max_iter)
        elif method == "Modified Secant Method":
            result = modified_secant_method(func_input, x0, delta, tol, max_iter)
        
        if result:
            root, error, iters, iterations = result
            
            st.success("✅ Root Found!")
            
            col7, col8, col9 = st.columns(3)
            with col7:
                st.metric("Root", f"{root:.10f}")
            with col8:
                st.metric("Final Error", f"{error:.2e}")
            with col9:
                st.metric("Iterations", iters)
            
            st.markdown("---")
            st.subheader("Iteration Details")
            df = pd.DataFrame(iterations)
            st.dataframe(df, use_container_width=True, height=400)
            
    except Exception as e:
        st.error(f"Error: {str(e)}")
        st.info("Please check your equation syntax and parameters.")

st.markdown("---")
st.markdown("### Examples")
st.markdown("- Polynomial: `x**3 - x - 2`")
st.markdown("- Trigonometric: `cos(x) - x`")
st.markdown("- Exponential: `exp(x) - 3*x`")
st.markdown("- Mixed: `x*sin(x) - 1`")