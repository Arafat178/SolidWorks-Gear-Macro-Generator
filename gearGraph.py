import matplotlib.pyplot as plt
import numpy as np

# Parameters
m = 2
z = 40
alpha = 20  # degrees

alpha_rad = np.radians(alpha)

r = (m * z) / 2
r_a = r + m
r_d = r - 1.25 * m
r_b = r * np.cos(alpha_rad)

# X range for circles
x = np.linspace(-50, 50, 400)

# Circle function
def circle_y(r, x):
    y_pos = np.sqrt(np.maximum(0, r**2 - x**2))
    y_neg = -y_pos
    return y_pos, y_neg

# Circles
y_b_pos, y_b_neg = circle_y(r_b, x)
y_d_pos, y_d_neg = circle_y(r_d, x)
y_a_pos, y_a_neg = circle_y(r_a, x)
y_p_pos, y_p_neg = circle_y(r, x)

# ---- INVOLUTE ----
t = np.linspace(0, 2, 200)  # parameter range

x_inv = r_b * (np.cos(t) + t * np.sin(t))
y_inv = r_b * (np.sin(t) - t * np.cos(t))

# Mirror involute (other side of tooth)
x_inv_m = x_inv
y_inv_m = -y_inv

# Plot circles
plt.plot(x, y_b_pos, 'k--', label='Base Circle')
plt.plot(x, y_b_neg, 'k--')

plt.plot(x, y_d_pos, 'r--', label='Dedendum Circle')
plt.plot(x, y_d_neg, 'r--')

plt.plot(x, y_a_pos, 'g--', label='Addendum Circle')
plt.plot(x, y_a_neg, 'g--')

plt.plot(x, y_p_pos, 'b--', label='Pitch Circle')
plt.plot(x, y_p_neg, 'b--')

# Plot involute
plt.plot(x_inv, y_inv, 'm', linewidth=2, label='Involute')
plt.plot(x_inv_m, y_inv_m, 'm', linewidth=2)

# Settings
plt.xlabel('X axis')
plt.ylabel('Y axis')
plt.title('Gear Geometry with Involute')

plt.axis('equal')
plt.grid()
plt.legend()

plt.show()