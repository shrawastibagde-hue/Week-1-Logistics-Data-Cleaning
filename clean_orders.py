import pandas as pd
df = pd.read_csv("data/olist_orders_dataset.csv")
date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]
for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors="coerce")
print("\nDate columns converted successfully!")
print("\nFirst 5 Rows:")
print(df.head()) 
print("\nDataset Information:")
df.info()
print("\nDataset Shape:")
print(df.shape)
print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Records:")
print(df.duplicated().sum())
print("\nMissing Values After Date Conversion:")
print(df.isnull().sum())
print("\nOrder Status Count:")
print(df["order_status"].value_counts())
print("\nMissing Delivery Dates by Order Status:")
print(
    df.groupby("order_status")[
        [
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date"
        ]
    ].apply(lambda x: x.isnull().sum())
)
missing_delivered = df[
    (df["order_status"] == "delivered") &
    (df["order_delivered_customer_date"].isnull())
]
print("\nDelivered Orders with Missing Delivery Dates:")
print(
    missing_delivered[
        [
            "order_id",
            "order_purchase_timestamp",
            "order_delivered_customer_date"
        ]
    ]
)
print("\nTotal:", len(missing_delivered))
print("\nDetailed Check of Delivered Orders:")
print(
    missing_delivered[
        [
            "order_id",
            "order_purchase_timestamp",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date"
        ]
    ].to_string(index=False)
)
print("\nChecking Date Consistency:")
invalid_dates = df[
    (
        df["order_approved_at"].notna() &
        (df["order_approved_at"] < df["order_purchase_timestamp"])
    ) |
    (
        df["order_delivered_carrier_date"].notna() &
        df["order_approved_at"].notna() &
        (df["order_delivered_carrier_date"] < df["order_approved_at"])
    ) |
    (
        df["order_delivered_customer_date"].notna() &
        df["order_delivered_carrier_date"].notna() &
        (df["order_delivered_customer_date"] < df["order_delivered_carrier_date"])
    )
]
print("\nRecords with Invalid Date Sequence:", len(invalid_dates))
print("\nInvalid Date Records:")
print(
    invalid_dates.to_string(index=False)
)
print("\nSTEP 13 COMPLETED SUCCESSFULLY!")
print("\nSTEP 14: Invalid Date Summary")
print("Total invalid records:", len(invalid_dates))
print("Invalid records by order status:")
print(invalid_dates["order_status"].value_counts())
print("\nSTEP 15: Date Error Analysis")
purchase_approval_error = (
    df["order_approved_at"].notna() &
    (df["order_approved_at"] < df["order_purchase_timestamp"])
)
approval_carrier_error = (
    df["order_approved_at"].notna() &
    df["order_delivered_carrier_date"].notna() &
    (df["order_delivered_carrier_date"] < df["order_approved_at"])
)
carrier_delivery_error = (
    df["order_delivered_carrier_date"].notna() &
    df["order_delivered_customer_date"].notna() &
    (df["order_delivered_customer_date"] < df["order_delivered_carrier_date"])
)
print("Approval before purchase errors:", purchase_approval_error.sum())
print("Carrier before approval errors:", approval_carrier_error.sum())
print("Customer delivery before carrier errors:", carrier_delivery_error.sum())
df["invalid_date_sequence"] = df.index.isin(invalid_dates.index)
df.to_csv("data/cleaned_orders_dataset.csv", index=False)
print("\nSTEP 16: Cleaned Dataset Saved Successfully!")
print("Total records:", len(df))
print("Invalid date records:", df["invalid_date_sequence"].sum())
print("Cleaned dataset shape:", df.shape)

