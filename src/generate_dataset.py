import pandas as pd
import numpy as np

np.random.seed(42)

n = 50000

merchant = [
    "Amazon",
    "Flipkart",
    "Myntra",
    "Swiggy",
    "Zomato",
    "Reliance",
    "DMart",
    "Petrol Pump",
    "Medical Store",
    "Airport"
]

location = [
    "Delhi",
    "Mumbai",
    "Punjab",
    "Bangalore",
    "Chennai",
    "Hyderabad",
    "Kolkata"
]

device = [
    "Android",
    "iPhone",
    "Laptop"
]

card = [
    "Visa",
    "MasterCard",
    "RuPay"
]

df = pd.DataFrame({

    "Amount":
        np.random.randint(10,50000,n),

    "Hour":
        np.random.randint(0,24,n),

    "Merchant":
        np.random.choice(merchant,n),

    "Location":
        np.random.choice(location,n),

    "Device":
        np.random.choice(device,n),

    "Card_Type":
        np.random.choice(card,n),

    "International":
        np.random.choice([0,1],n,p=[0.9,0.1]),

    "Weekend":
        np.random.choice([0,1],n),

    "Previous_Fraud":
        np.random.choice([0,1],n,p=[0.95,0.05]),

    "Fraud":0
})

fraud = (
    (df["Amount"] > 30000)
    &
    (df["International"] == 1)
)

fraud |= (
    (df["Hour"] < 5)
    &
    (df["Amount"] > 10000)
)

fraud |= (
    (df["Previous_Fraud"] == 1)
    &
    (df["Amount"] > 5000)
)

df.loc[fraud,"Fraud"] = 1

df.to_csv(
    "data/synthetic/real_world_transactions.csv",
    index=False
)

print(df.head())
print(df["Fraud"].value_counts())