# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("../data/employees.csv")

df.head()

# %% [markdown]
# ## Data Overview

# %%
print("Rows:", len(df))
print(df.info())
print(df.describe())

# %% [markdown]
# ## Chennai Employee Analysis

# %%
chennai = df[df["city"] == "Chennai"]

print(chennai)

# %% [markdown]
# ## Salary Analysis

# %%
high_earners = df[df["salary"] > 50000]

print("High earners:", len(high_earners))

plt.hist(df["salary"])
plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.show()

# %% [markdown]
# ## Performance Measurement

# %%
%timeit df["salary"].mean()


