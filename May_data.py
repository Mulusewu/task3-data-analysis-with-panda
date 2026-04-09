import pandas as pd

# 1. Create the dictionary with 5 columns and 15 rows
dev_data = {
    'Developer': ['Mulualem', 'Helen', 'Nala', 'Tesfish', 'Brilliant', 
                  'Aman', 'Saron', 'Elias', 'Hana', 'Yonas', 
                  'Meti', 'Dawit', 'Ruth', 'Kaleb', 'Abdi'],
    'Language': ['Python', 'JS', 'TypeScript', 'Python', 'Go', 
                 'JS', 'Python', 'TS', 'Java', 'Python', 
                 'Go', 'C++', 'Python', 'JS', 'Java'],
    'Hours_Logged': [45, 38, 50, 42, 55, 30, 48, 44, 40, 52, 35, 41, 49, 36, 43],
    'PRs_Merged': [12, 8, 15, 10, 20, 5, 11, 9, 7, 14, 6, 8, 13, 7, 9],
    'Bugs_Fixed': [5, 3, 7, 4, 10, 2, 6, 5, 4, 8, 3, 4, 6, 3, 5]
}

# 2. Assign custom index (Dev_01, Dev_02, etc.)
custom_indices = [f"Dev_{i:02d}" for i in range(1, 16)]

# 3. Create DataFrame
df_dev = pd.DataFrame(dev_data, index=custom_indices)

print("--- Part 1: Custom Developer Dataset ---")
print(df_dev.head())