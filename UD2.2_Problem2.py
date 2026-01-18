import numpy as np
import matplotlib.pyplot as plt

def calculate_pn(n, n_bar):
    """Calculates the probability p(n) for a given n and mean n_bar."""
    return (1 / (n_bar + 1)) * (n_bar / (n_bar + 1))**n

# Define the range for n_bar (average photon-pair number)
n_bar_range = np.linspace(0.01, 10, 500)

plt.figure(figsize=(10, 6))

# Plot for n = 1, 2, and 3
for n in [1, 2, 3]:
    p_values = calculate_pn(n, n_bar_range)
    plt.plot(n_bar_range, p_values, label=f'n = {n}', linewidth=2)
    
    # Mark the peak (where n_bar = n)
    peak_y = calculate_pn(n, n)
    plt.scatter([n], [peak_y], color='red', zorder=5)
    plt.annotate(f'Peak at $\\bar{{n}}$={n}', (n, peak_y), 
                 textcoords="offset points", xytext=(0,10), ha='center', fontsize=9)

# Formatting the plot
plt.title('Probability $p(n)$ vs Average Photon-Pair Number $\\bar{n}$', fontsize=14)
plt.xlabel('Average Photon-Pair Number ($\\bar{n}$)', fontsize=12)
plt.ylabel('Probability $p(n)$', fontsize=12)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)
plt.xlim(0, 10)
plt.ylim(0, 0.3)

plt.show()
