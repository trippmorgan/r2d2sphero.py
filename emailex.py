import pandas as pd

# 1. Read in the Excel file
file_path = "/mnt/data/Ranked_Customers_With_Contact.xlsx"
df = pd.read_excel(file_path)

# 2. Filter to only rows with a non-null, non-empty Email
filtered_df = df[df["Email"].notnull() & (df["Email"].str.strip() != "")]

# 3. Sort in descending order by Total Spend
ranked_df = filtered_df.sort_values("Total Spend", ascending=False)

# 4. Preview the top 10 customers by total spend
print(ranked_df.head(10))
