import matplotlib.pyplot as plt
import numpy as np

# Create values from 0 to 2π
x = np.linspace(0, 2 * np.pi, 100)

# Compute sine and cosine values
y1 = np.sin(x)
y2 = np.cos(x)

# Plot graphs
plt.plot(x, y1, label='Sine', color='blue')
plt.plot(x, y2, label='Cosine', color='red')

# Add labels and title
plt.title("Sine and Cosine Graph")
plt.xlabel("X values (radians)")
plt.ylabel("Y values")
plt.legend()

# Show the graph
plt.show()
