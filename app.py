import streamlit as st
import math
import sympy
from sympy import symbols, Eq, solve, simplify
import numpy as np
import statistics
import re

x, y, z = symbols('x y z')

# Page Setup
st.set_page_config(page_title="MathGenius Hub", layout="centered")
# --- Title & Subtitle ---
st.markdown('<div class="title">🧠 MathGenius Hub</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Your All-in-One Math Solver – Fast, Smart & Interactive</div>', unsafe_allow_html=True)

# --- Custom Background CSS ---
import base64

def set_bg_from_local(image_path):
    with open(image_path, "rb") as img_file:
        encoded = base64.b64encode(img_file.read()).decode()
    css = f"""
    <style>
    .stApp {{
        background-image: url("data:image/png;base64,{encoded}");
        background-size: cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
        background-position: center;
    }}
    .title {{
        text-align: center;
        font-size: 3em;
        font-weight: bold;
        color: #FFD700;
        margin-bottom: 0.2em;
    }}
    .subtitle {{
        text-align: center;
        font-size: 1.4em;
        color: #cccccc;
        margin-bottom: 2em;
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

# 👇 Use the absolute path for now:
set_bg_from_local("C:/Users/rawad/Desktop/Maths/maths.png")
# --- End of Custom Background CSS ---

# --- Main Content ---
# Sidebar
st.sidebar.title("📚 Choose Math Topic")
option = st.sidebar.selectbox("Select:", [
    "Basic Arithmetic",
    "Algebra Solver",
    "Simplify Expression",
    "Mean / Median / Mode",
    "Variance & Covariance",
    "Check Prime Number",
    "List Prime Numbers",
    "List Non-Prime Numbers",
    "Find GCD / HCF",
    "Trigonometry",
    "Linear Algebra (2x2 Matrix)"
])

# Basic Arithmetic
if option == "Basic Arithmetic":
    expr = st.text_input("Enter arithmetic expression (e.g. 5 + 3 * 2):")
    if st.button("Solve"):
        try:
            # Basic security check - only allow math operations
            if not re.match(r'^[\d+\-*/().\s]+$', expr):
                raise ValueError("Invalid characters in expression")
            result = eval(expr)
            st.success(f"Result: {result}")
        except Exception as e:
            st.error(f"Error: {e}")

# Algebra Solver
elif option == "Algebra Solver":
    eqn = st.text_input("Enter equation (e.g. 2*x + 5 = 11):")
    if st.button("Solve Equation"):
        try:
            if '=' not in eqn:
                raise ValueError("Equation must contain '=' sign")
            left, right = eqn.split('=', 1)  # Split on first '=' only
            equation = Eq(sympy.sympify(left), sympy.sympify(right))
            solution = solve(equation)
            st.success(f"Solution: {solution}")
        except Exception as e:
            st.error(f"Error: {e}")

# Simplify Expression
elif option == "Simplify Expression":
    expression = st.text_input("Enter expression (e.g. (x**2 + 2*x + 1)):")
    if st.button("Simplify"):
        try:
            simplified = simplify(sympy.sympify(expression))
            st.success(f"Simplified: {simplified}")
        except Exception as e:
            st.error(f"Error: {e}")

# Mean, Median, Mode
elif option == "Mean / Median / Mode":
    nums = st.text_input("Enter numbers (comma-separated):")
    
    if st.button("Calculate"):
        if not nums.strip():
            st.error("Please enter some numbers.")
        else:
            try:
                raw_items = nums.split(',')
                numbers = []
                for item in raw_items:
                    item = item.strip()
                    if item:
                        try:
                            numbers.append(float(item))
                        except ValueError:
                            st.error(f"Invalid number: '{item}'. Please enter only valid numbers.")
                            break

                if not numbers:
                    st.error("No valid numbers entered.")
                else:
                    st.success("Calculation results:")
                    st.write(f"• Mean: {statistics.mean(numbers):.4f}")
                    st.write(f"• Median: {statistics.median(numbers):.4f}")
                    
                    try:
                        mode_val = statistics.mode(numbers)
                        st.write(f"• Mode: {mode_val:.4f}")
                    except statistics.StatisticsError:
                        if hasattr(statistics, 'multimode'):
                            modes = statistics.multimode(numbers)
                            if len(modes) == len(numbers):
                                st.warning("• Mode: No mode (all values are unique)")
                            else:
                                st.warning(f"• Multiple modes: {', '.join(f'{m:.4f}' for m in modes)}")
                        else:
                            st.warning("• Mode: No unique mode found")

            except Exception as e:
                st.error(f"An error occurred: {e}")

# Variance & Covariance
elif option == "Variance & Covariance":
    x_data = st.text_input("X values (comma-separated):")
    y_data = st.text_input("Y values (comma-separated):")
    if st.button("Calculate"):
        try:
            x_vals = np.array(list(map(float, x_data.split(','))))
            y_vals = np.array(list(map(float, y_data.split(','))))
            
            if len(x_vals) != len(y_vals):
                st.error("X and Y must have the same number of values")
            else:
                st.write(f"• Variance of X: {np.var(x_vals):.4f}")
                st.write(f"• Variance of Y: {np.var(y_vals):.4f}")
                st.write("• Covariance Matrix:")
                st.write(np.cov(x_vals, y_vals))
        except Exception as e:
            st.error(f"Error: {e}")

# Prime Checker
elif option == "Check Prime Number":
    n = st.number_input("Enter a number:", min_value=0, step=1)
    if st.button("Check"):
        if n < 2:
            st.error("Not a prime number")
        else:
            is_prime = sympy.isprime(int(n))
            if is_prime:
                st.success(f"{int(n)} is a prime number")
            else:
                st.warning(f"{int(n)} is not a prime number")

# List Prime Numbers
elif option == "List Prime Numbers":
    max_val = st.number_input("List primes up to:", min_value=2, step=1)
    if st.button("Generate"):
        primes = list(sympy.primerange(2, int(max_val) + 1))
        st.success(f"Prime numbers up to {int(max_val)}:")
        st.write(primes)

# List Non-Prime Numbers
elif option == "List Non-Prime Numbers":
    max_val = st.number_input("List non-primes up to:", min_value=2, step=1)
    if st.button("Generate"):
        primes = set(sympy.primerange(2, int(max_val) + 1))
        non_primes = [i for i in range(2, int(max_val) + 1) if i not in primes]
        st.success(f"Non-prime numbers up to {int(max_val)}:")
        st.write(non_primes)

# GCD / HCF
elif option == "Find GCD / HCF":
    a = st.number_input("Enter first number:", min_value=1, step=1)
    b = st.number_input("Enter second number:", min_value=1, step=1)
    if st.button("Find GCD"):
        gcd = math.gcd(int(a), int(b))
        st.success(f"GCD of {int(a)} and {int(b)} is {gcd}")

# Trigonometry
elif option == "Trigonometry":
    angle_deg = st.number_input("Enter angle in degrees:", value=0.0)
    if st.button("Calculate"):
        rad = math.radians(angle_deg)
        st.write(f"• sin({angle_deg}°) = {math.sin(rad):.6f}")
        st.write(f"• cos({angle_deg}°) = {math.cos(rad):.6f}")
        st.write(f"• tan({angle_deg}°) = {math.tan(rad):.6f}")
        if angle_deg % 90 == 0 and angle_deg % 180 != 0:
            st.warning("Note: tan() is undefined for 90° and 270°")

# Linear Algebra
elif option == "Linear Algebra (2x2 Matrix)":
    st.write("Enter two 2x2 matrices (comma-separated rows):")
    m1 = st.text_area("Matrix A", "1,2\n3,4")
    m2 = st.text_area("Matrix B", "5,6\n7,8")
    
    if st.button("Multiply"):
        try:
            # Parse matrices
            A = np.array([list(map(float, row.split(','))) for row in m1.strip().split('\n') if row.strip()])
            B = np.array([list(map(float, row.split(','))) for row in m2.strip().split('\n') if row.strip()])
            
            # Validate dimensions
            if A.shape != (2, 2) or B.shape != (2, 2):
                st.error("Both matrices must be 2x2")
            else:
                result = np.dot(A, B)
                st.success("Result Matrix (A × B):")
                st.write(result)
        except Exception as e:
            st.error(f"Error: {e}")
