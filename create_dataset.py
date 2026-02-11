import pandas as pd
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

# Create synthetic pumpkin seed data based on the project requirements
n_samples = 2500

# Generate data for two classes: Çerçevelik (0) and Ürgüp Sivrisi (1)
classes = np.random.choice([0, 1], size=n_samples)

# Generate features with different distributions for each class
data = []
for cls in classes:
    if cls == 0:  # Çerçevelik class
        area = np.random.uniform(50000, 110000)
        perimeter = np.random.uniform(800, 1200)
        major_axis = np.random.uniform(300, 450)
        minor_axis = np.random.uniform(200, 250)
        convex_area = area * np.random.uniform(1.0, 1.05)
        equiv_diameter = np.random.uniform(250, 380)
        eccentricity = np.random.uniform(0.6, 0.9)
        solidity = np.random.uniform(0.98, 1.0)
        extent = np.random.uniform(0.65, 0.78)
        roundness = np.random.uniform(0.7, 0.9)
        aspect_ratio = np.random.uniform(1.4, 2.1)
        compactness = np.random.uniform(0.7, 0.85)
    else:  # Ürgüp Sivrisi class
        area = np.random.uniform(45000, 100000)
        perimeter = np.random.uniform(750, 1150)
        major_axis = np.random.uniform(280, 420)
        minor_axis = np.random.uniform(180, 240)
        convex_area = area * np.random.uniform(1.0, 1.05)
        equiv_diameter = np.random.uniform(240, 360)
        eccentricity = np.random.uniform(0.65, 0.92)
        solidity = np.random.uniform(0.97, 1.0)
        extent = np.random.uniform(0.63, 0.76)
        roundness = np.random.uniform(0.65, 0.88)
        aspect_ratio = np.random.uniform(1.6, 2.4)
        compactness = np.random.uniform(0.65, 0.82)
    
    data.append([
        area, perimeter, major_axis, minor_axis, convex_area, equiv_diameter,
        eccentricity, solidity, extent, roundness, aspect_ratio, compactness, cls
    ])

# Create DataFrame
df = pd.DataFrame(data, columns=[
    'Area', 'Perimeter', 'Major_Axis_Length', 'Minor_Axis_Length', 'Convex_Area',
    'Equiv_Diameter', 'Eccentricity', 'Solidity', 'Extent', 'Roundness',
    'Aspect_Ration', 'Compactness', 'Class'
])

# Map numeric classes to names
df['Class'] = df['Class'].map({0: 'Çerçevelik', 1: 'Ürgüp Sivrisi'})

# Save to Excel
df.to_excel('/home/claude/pumpkin_project/Pumpkin_Seeds_Dataset.xlsx', index=False)
print(f"Dataset created with {len(df)} samples")
print(f"Class distribution:\n{df['Class'].value_counts()}")
