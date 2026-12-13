import pandas as pd

data = {
    "Name": ["Mayank", "Rahul", "Mayank", "Aditi", "Rahul"],
    "Age": [20, 21, 20, 19, 21],
    "City": ["Roorkee", "Delhi", "Roorkee", "Dehradun", "Delhi"]
}

df = pd.DataFrame(data)

df.to_excel("data.xlsx", index=False)

print("data.xlsx created successfully!")