
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return x**2 + 4*x + 4

def df(x):
    return 2*x + 4

def gradient_descent(starting_point, learning_rate, iterations):

    x = starting_point

    x_history = [x]
    y_history = [f(x)]

    for i in range(iterations):

        # Update x using Gradient Descent
        x = x - learning_rate * df(x)

        x_history.append(x)
        y_history.append(f(x))

        print(
            f"Iteration {i+1}: "
            f"x = {x:.4f}, f(x) = {f(x):.4f}"
        )

    return x, x_history, y_history

starting_point = 0
learning_rate = 0.1
iterations = 100

minimum, x_history, y_history = gradient_descent(
    starting_point,
    learning_rate,
    iterations
)

print("\nLocal Minimum:")
print(f"x = {minimum:.4f}")
print(f"f(x) = {f(minimum):.4f}")

x_vals = np.linspace(-10, 2, 100)
y_vals = f(x_vals)

plt.figure(figsize=(8, 5))

plt.plot(
    x_vals,
    y_vals,
    label="f(x) = x^2 + 4x + 4"
)

# Mark minimum point
plt.scatter(
    minimum,
    f(minimum),
    color="red",
    label="Local Minimum"
)

plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Gradient Descent Visualization")

plt.legend()
plt.grid()

plt.show()

plt.figure(figsize=(8, 5))

plt.plot(
    range(len(y_history)),
    y_history,
    marker="o"
)

plt.xlabel("Iterations")
plt.ylabel("Function Value")

plt.title("Gradient Descent Convergence")

plt.grid()
plt.show()