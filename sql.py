# It is used to insert big dataset to mysql through pandas and sqlalchemy.

import pandas as pd
from sqlalchemy import create_engine

# create engine (IMPORTANT)
engine = create_engine(
    "mysql+pymysql://root:Mitansh%40636782@localhost/online_retail"
)

# read csv
df = pd.read_csv("OnlineRetail.csv", encoding='ISO-8859-1')

# insert into MySQL
df.to_sql("data", con=engine, if_exists="replace", index=False)

print("Data inserted successfully!")


