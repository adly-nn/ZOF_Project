import math

def parse_equation(eq_str, x_val):
    """Safely evaluate mathematical expression"""
    try:
        # Replace common math functions
        eq_str = eq_str.replace('^', '**')
        eq_str = eq_str.replace('x', str(x_val))
        
        # Safe evaluation with math functions
        allowed_names = {
            'sin': math.sin, 'cos': math.cos, 'tan': math.tan,
            'exp': math.exp, 'log': math.log, 'sqrt': math.sqrt,
            'pi': math.pi, 'e': math.e
        }
        return eval(eq_str, {"__builtins__": {}}, allowed_names)
    except:
        return None

def derivative(func_str, x_val, h=1e-7):
    """Numerical derivative using central difference"""
    return (parse_equation(func_str, x_val + h) - parse_equation(func_str, x_val - h)) / (2 * h)

def bisection_method(func_str, a, b, tol, max_iter):
    """Bisection Method"""
    print("\n" + "="*80)
    print("BISECTION METHOD")
    print("="*80)
    print(f"{'Iter':<6} {'a':<15} {'b':<15} {'c':<15} {'f(c)':<15} {'Error':<15}")
    print("-"*80)
    
    iterations = []
    for i in range(max_iter):
        c = (a + b) / 2
        fc = parse_equation(func_str, c)
        fa = parse_equation(func_str, a)
        
        error = abs(b - a) / 2
        iterations.append({'iter': i+1, 'a': a, 'b': b, 'c': c, 'fc': fc, 'error': error})
        
        print(f"{i+1:<6} {a:<15.8f} {b:<15.8f} {c:<15.8f} {fc:<15.8f} {error:<15.8f}")
        
        if error < tol or abs(fc) < tol:
            print("\n" + "="*80)
            print(f"Root found: {c:.10f}")
            print(f"Final error: {error:.10e}")
            print(f"Iterations: {i+1}")
            print("="*80)
            return c, error, i+1
        
        if fa * fc < 0:
            b = c
        else:
            a = c
    
    return c, error, max_iter

def regula_falsi_method(func_str, a, b, tol, max_iter):
    """Regula Falsi (False Position) Method"""
    print("\n" + "="*80)
    print("REGULA FALSI METHOD")
    print("="*80)
    print(f"{'Iter':<6} {'a':<15} {'b':<15} {'c':<15} {'f(c)':<15} {'Error':<15}")
    print("-"*80)
    
    c_old = a
    for i in range(max_iter):
        fa = parse_equation(func_str, a)
        fb = parse_equation(func_str, b)
        c = (a * fb - b * fa) / (fb - fa)
        fc = parse_equation(func_str, c)
        
        error = abs(c - c_old) if i > 0 else abs(b - a)
        
        print(f"{i+1:<6} {a:<15.8f} {b:<15.8f} {c:<15.8f} {fc:<15.8f} {error:<15.8f}")
        
        if error < tol or abs(fc) < tol:
            print("\n" + "="*80)
            print(f"Root found: {c:.10f}")
            print(f"Final error: {error:.10e}")
            print(f"Iterations: {i+1}")
            print("="*80)
            return c, error, i+1
        
        if fa * fc < 0:
            b = c
        else:
            a = c
        
        c_old = c
    
    return c, error, max_iter

def secant_method(func_str, x0, x1, tol, max_iter):
    """Secant Method"""
    print("\n" + "="*80)
    print("SECANT METHOD")
    print("="*80)
    print(f"{'Iter':<6} {'x0':<15} {'x1':<15} {'x2':<15} {'f(x2)':<15} {'Error':<15}")
    print("-"*80)
    
    for i in range(max_iter):
        f0 = parse_equation(func_str, x0)
        f1 = parse_equation(func_str, x1)
        
        if abs(f1 - f0) < 1e-12:
            print("Division by zero encountered!")
            break
        
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        f2 = parse_equation(func_str, x2)
        error = abs(x2 - x1)
        
        print(f"{i+1:<6} {x0:<15.8f} {x1:<15.8f} {x2:<15.8f} {f2:<15.8f} {error:<15.8f}")
        
        if error < tol or abs(f2) < tol:
            print("\n" + "="*80)
            print(f"Root found: {x2:.10f}")
            print(f"Final error: {error:.10e}")
            print(f"Iterations: {i+1}")
            print("="*80)
            return x2, error, i+1
        
        x0, x1 = x1, x2
    
    return x2, error, max_iter

def newton_raphson_method(func_str, x0, tol, max_iter):
    """Newton-Raphson Method"""
    print("\n" + "="*80)
    print("NEWTON-RAPHSON METHOD")
    print("="*80)
    print(f"{'Iter':<6} {'x':<15} {'f(x)':<15} {'f\'(x)':<15} {'x_new':<15} {'Error':<15}")
    print("-"*80)
    
    x = x0
    for i in range(max_iter):
        fx = parse_equation(func_str, x)
        dfx = derivative(func_str, x)
        
        if abs(dfx) < 1e-12:
            print("Derivative too small!")
            break
        
        x_new = x - fx / dfx
        error = abs(x_new - x)
        
        print(f"{i+1:<6} {x:<15.8f} {fx:<15.8f} {dfx:<15.8f} {x_new:<15.8f} {error:<15.8f}")
        
        if error < tol or abs(fx) < tol:
            print("\n" + "="*80)
            print(f"Root found: {x_new:.10f}")
            print(f"Final error: {error:.10e}")
            print(f"Iterations: {i+1}")
            print("="*80)
            return x_new, error, i+1
        
        x = x_new
    
    return x, error, max_iter

def fixed_point_iteration(func_str, x0, tol, max_iter):
    """Fixed Point Iteration Method"""
    print("\n" + "="*80)
    print("FIXED POINT ITERATION METHOD")
    print("="*80)
    print(f"{'Iter':<6} {'x':<15} {'g(x)':<15} {'Error':<15}")
    print("-"*80)
    
    x = x0
    for i in range(max_iter):
        g_x = parse_equation(func_str, x)
        error = abs(g_x - x)
        
        print(f"{i+1:<6} {x:<15.8f} {g_x:<15.8f} {error:<15.8f}")
        
        if error < tol:
            print("\n" + "="*80)
            print(f"Root found: {g_x:.10f}")
            print(f"Final error: {error:.10e}")
            print(f"Iterations: {i+1}")
            print("="*80)
            return g_x, error, i+1
        
        x = g_x
    
    return x, error, max_iter

def modified_secant_method(func_str, x0, delta, tol, max_iter):
    """Modified Secant Method"""
    print("\n" + "="*80)
    print("MODIFIED SECANT METHOD")
    print("="*80)
    print(f"{'Iter':<6} {'x':<15} {'f(x)':<15} {'f(x+δx)':<15} {'x_new':<15} {'Error':<15}")
    print("-"*80)
    
    x = x0
    for i in range(max_iter):
        fx = parse_equation(func_str, x)
        fx_delta = parse_equation(func_str, x + delta * x)
        
        if abs(fx_delta - fx) < 1e-12:
            print("Division by zero encountered!")
            break
        
        x_new = x - fx * (delta * x) / (fx_delta - fx)
        error = abs(x_new - x)
        
        print(f"{i+1:<6} {x:<15.8f} {fx:<15.8f} {fx_delta:<15.8f} {x_new:<15.8f} {error:<15.8f}")
        
        if error < tol or abs(fx) < tol:
            print("\n" + "="*80)
            print(f"Root found: {x_new:.10f}")
            print(f"Final error: {error:.10e}")
            print(f"Iterations: {i+1}")
            print("="*80)
            return x_new, error, i+1
        
        x = x_new
    
    return x, error, max_iter

def main():
    print("\n" + "="*80)
    print(" "*20 + "ZERO OF FUNCTION (ZOF) FINDER")
    print("="*80)
    
    methods = {
        '1': 'Bisection Method',
        '2': 'Regula Falsi Method',
        '3': 'Secant Method',
        '4': 'Newton-Raphson Method',
        '5': 'Fixed Point Iteration',
        '6': 'Modified Secant Method'
    }
    
    print("\nAvailable Methods:")
    for key, value in methods.items():
        print(f"{key}. {value}")
    
    choice = input("\nSelect method (1-6): ")
    
    if choice not in methods:
        print("Invalid choice!")
        return
    
    print(f"\nYou selected: {methods[choice]}")
    print("\nNote: Use 'x' as variable. Supported: +, -, *, /, ** (or ^), sin, cos, tan, exp, log, sqrt")
    
    func_str = input("Enter equation (e.g., x**3 - x - 2): ")
    tol = float(input("Enter tolerance (e.g., 1e-6): "))
    max_iter = int(input("Enter maximum iterations: "))
    
    if choice == '1':
        a = float(input("Enter lower bound (a): "))
        b = float(input("Enter upper bound (b): "))
        bisection_method(func_str, a, b, tol, max_iter)
    
    elif choice == '2':
        a = float(input("Enter lower bound (a): "))
        b = float(input("Enter upper bound (b): "))
        regula_falsi_method(func_str, a, b, tol, max_iter)
    
    elif choice == '3':
        x0 = float(input("Enter first initial guess (x0): "))
        x1 = float(input("Enter second initial guess (x1): "))
        secant_method(func_str, x0, x1, tol, max_iter)
    
    elif choice == '4':
        x0 = float(input("Enter initial guess (x0): "))
        newton_raphson_method(func_str, x0, tol, max_iter)
    
    elif choice == '5':
        print("\nNote: Enter g(x) such that x = g(x)")
        func_str = input("Enter g(x) (e.g., (x**3 - 2)**(1/3)): ")
        x0 = float(input("Enter initial guess (x0): "))
        fixed_point_iteration(func_str, x0, tol, max_iter)
    
    elif choice == '6':
        x0 = float(input("Enter initial guess (x0): "))
        delta = float(input("Enter delta (δ, e.g., 0.01): "))
        modified_secant_method(func_str, x0, delta, tol, max_iter)

if __name__ == "__main__":
    main()