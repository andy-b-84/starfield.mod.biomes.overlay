# Creating a proof-of-concept Python script to generate a biome map for a planet
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os

# Define grid size
grid_size = 50

# Define biome types and corresponding colors
biomes = ['Desert', 'Forest', 'Tundra', 'Ocean']
biome_colors = {
    'Desert': '#EDC9AF',  # Sandy brown
    'Forest': '#228B22',  # Forest green
    'Tundra': '#ADD8E6',  # Light blue
    'Ocean': '#1E90FF'    # Dodger blue
}

# Generate a random biome assignment for each cell in the grid
np.random.seed(42)  # For reproducibility
biome_grid = np.random.choice(biomes, size=(grid_size, grid_size))

# Create a color grid based on biome assignments
color_grid = np.vectorize(biome_colors.get)(biome_grid)

# Plot the biome map
fig, ax = plt.subplots(figsize=(10, 10))
ax.imshow(color_grid, aspect='equal')

# Create legend
patches = [mpatches.Patch(color=color, label=biome) for biome, color in biome_colors.items()]
ax.legend(handles=patches, loc='upper right', bbox_to_anchor=(1.15, 1))

# Remove axis ticks
ax.set_xticks([])
ax.set_yticks([])
ax.set_title('Simulated Biome Map')

# Save the figure
output_path = "/mnt/data/biome_map.png"
plt.savefig(output_path, bbox_inches='tight')
plt.close()

print("Generated a simulated 50x50 biome map and saved it as biome_map.png")
