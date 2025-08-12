import pandas as pd
from sqlalchemy import create_engine

# 1) CSV वाचा
df = pd.read_csv("online_sales_cleaned.csv", parse_dates=["order_date"])

# 2) amount अंकात बदल
df['amount'] = pd.to_numeric(df['amount'], errors='coerce')

# 3) रिकामे आणि निगेटिव्ह values काढा
df = df.dropna(subset=['order_date', 'amount', 'product_id'])
df = df[df['amount'] > 0]

# 4) MySQL कनेक्शन स्ट्रिंग
username = "salesuser"         # तुझा MySQL user
password = "yourpassword"      # त्या user चा पासवर्ड
host = "localhost"             # MySQL चालू असलेला host
database = "salesdb"           # Database नाव

engine = create_engine(f"mysql+pymysql://{username}:{password}@{host}/{database}?charset=utf8mb4")

# 5) Data MySQL मध्ये टाका
df.to_sql("orders", con=engine, if_exists="replace", index=False)

print("✅ Data MySQL मध्ये यशस्वीरित्या टाकला गेला!")
