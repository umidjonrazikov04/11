# Importing libraries
import numpy as np
import matplotlib.pyplot as plt

# Function to calculate reaction velocity using Michaelis-Menten equation
# v = (Vmax * [S]) / (Km + [S])
def michaelis_menten(Vmax, Km, S):
    return (Vmax * S) / (Km + S)

# Generate substrate concentration data
substrate_concentration = np.linspace(0, 10, 100)  # from 0 to 10 mM
Vmax = 10.0  # Maximum reaction velocity
Km = 1.0  # Michaelis constant
velocities = michaelis_menten(Vmax, Km, substrate_concentration)

# Plotting the results
plt.plot(substrate_concentration, velocities)
plt.title('Michaelis-Menten Kinetics')
plt.xlabel('[S] (mM)')
plt.ylabel('Reaction Velocity (V)')
plt.grid(True)
plt.show()