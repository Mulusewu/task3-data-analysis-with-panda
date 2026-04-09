# Load the dataset
import pandas as pd


df = pd.read_csv('./dataset-2.csv')

# Step 1: Exploration
print("\n--- Titanic Exploration ---")
print(df.info())

# Step 2: Cleaning
# Fill Age with median
df['Age'] = df['Age'].fillna(df['Age'].median())

# Fill Embarked with mode (taking the first value of the mode series)
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

# Drop Cabin
df.drop(columns=['Cabin'], inplace=True)

# Remove Duplicates
df.drop_duplicates(inplace=True)





# Create Age Groups for analysis
bins = [0, 12, 18, 60, 100]
labels = ['Child', 'Teen', 'Adult', 'Senior']
df['AgeGroup'] = pd.cut(df['Age'], bins=bins, labels=labels)

print("\n--- Survival Insights ---")
# Survival rate by gender
print(df.groupby('Sex')['Survived'].mean())

# Survival rate by class
print(df.groupby('Pclass')['Survived'].mean())

# Average age per class
print(df.groupby('Pclass')['Age'].mean())


# Female passengers who survived
survived_females = df[(df['Sex'] == 'female') & (df['Survived'] == 1)]

# Children (under 12) who survived
survived_children = df[(df['Age'] < 12) & (df['Survived'] == 1)]

# 1st Class passengers
first_class = df[df['Pclass'] == 1]