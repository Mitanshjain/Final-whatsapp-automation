import mysql.connector
from groq import Groq
from config import GROQ_API_KEY, DB_CONFIG

client = Groq(api_key=GROQ_API_KEY)

def get_db():
    return mysql.connector.connect(**DB_CONFIG)

def clean_sql(raw):
    raw = raw.strip()
    if "```sql" in raw: return raw.split("```sql")[1].split("```")[0].strip()
    if "```"    in raw: return raw.split("```")[1].split("```")[0].strip()
    for line in raw.splitlines():
        if "select" in line.lower(): return line.strip()
    return raw

def generate_sql(user_query):
    prompt = f"""You are a MySQL expert.
Schema: data(InvoiceNO, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country)
Rules: Only return SQL. Only SELECT. No explanation.
Question: {user_query}"""
    r = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    return clean_sql(r.choices[0].message.content)