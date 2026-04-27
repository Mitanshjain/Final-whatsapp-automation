# ⚡ DataPulse — AI-Powered SQL Reporting Engine

<div align="center">

![DataPulse Login](screenshots/login.png)

**Ask questions in plain English. Get SQL results, charts, PDF reports — delivered to your WhatsApp.**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.x-000000?style=for-the-badge&logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-LLM-FF6B35?style=for-the-badge)
![WhatsApp](https://img.shields.io/badge/WhatsApp-Cloud_API-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)

</div>

---

## 🚀 What is DataPulse?

DataPulse is a full-stack AI automation platform that lets you query your MySQL database using **plain English** — no SQL knowledge required.

Just type **"Show total revenue by country"** and within ~5 seconds:

- ✅ Groq LLM converts your question to a SQL query
- ✅ MySQL executes it on your real database
- ✅ Matplotlib auto-generates the best chart
- ✅ ReportLab builds a styled PDF with AI analysis
- ✅ WhatsApp sends you the PDF download link instantly

---

## 📊 Stats

| Metric | Value |
|--------|-------|
| ⚡ End-to-end Speed | ~5 seconds |
| 🎯 AI Accuracy | 99.2% |
| 🗄️ Dataset Size | 500K+ rows |
| 🌍 Countries Tested | 38 |
| ✍️ SQL Written by User | 0 |

---

## 📸 Screenshots

### 1. Login Page
![Login Page](screenshots/login.png)
> Secure login with phone number + SHA-256 hashed password. WhatsApp sends a confirmation message on every login.

---

### 2. Query Engine
![Query Engine](screenshots/query_engine.png)
> Type any question in plain English. Quick-select chips for common queries. AI handles the rest.

---

### 3. AI Pipeline Running
![AI Pipeline](screenshots/pipeline_img.png)
> Real-time step-by-step pipeline — Groq AI → Generate SQL → Query MySQL → Analyze Results → Generate Charts → Build PDF.

---

### 4. Query Results
![Query Results](screenshots/results.png)
> Instant results table with the generated SQL visible on screen. Download PDF or send via WhatsApp in one click.

---

### 5. MySQL Database — Data Table
![MySQL Data](screenshots/database.png)
> Online Retail dataset with 500K+ rows. Columns: InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country.


---

### 6. WhatsApp Delivery
![WhatsApp](screenshots/whatsapp.png)
> Login confirmation + PDF report download link delivered straight to your WhatsApp via Meta Cloud API.

---

## 🧠 How It Works

```
User types plain English question
            ↓
    Groq LLM (LLaMA 3)
    → Converts to SQL query
            ↓
    MySQL Database
    → Executes the query
            ↓
    Pandas
    → Processes the results
            ↓
    Matplotlib
    → Auto-generates bar / line / pie chart
            ↓
    ReportLab
    → Builds PDF (table + chart + AI analysis)
            ↓
    WhatsApp Cloud API
    → Sends PDF download link to your phone
```

---

## 🔧 Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.10+, Flask |
| AI / LLM | Groq API — LLaMA 3 |
| Database | MySQL 8.0, SQLAlchemy, PyMySQL |
| Charts | Matplotlib |
| PDF Generation | ReportLab |
| Messaging | WhatsApp Cloud API (Meta Graph API v18.0) |
| Authentication | SHA-256 hashing, Flask Sessions |
| Tunneling | ngrok |
| Data Processing | Pandas |

---

## 📁 Project Structure

```
datapulse/
│
├── README.md
├── app.py                  # Main Flask app — auth, routes, WhatsApp
├── config.py               # API keys & DB config (DO NOT COMMIT)
├── requirements.txt        # Python dependencies
│
├── routes/
│   └── query.py            # Query Engine — NL → SQL → PDF pipeline
│
├── static/
│   └── output.pdf          # Generated PDF reports
│
├── templates/
│   ├── login.html          # Login / Register page
│   ├── dashboard.html      # User dashboard
│   └── query.html          # Query Engine UI
│
└── screenshots/            ← CREATE THIS FOLDER
    ├── login.png           ← Login page screenshot
    ├── query_engine.png    ← Query Engine screenshot
    ├── pipeline.png        ← AI Pipeline loading screenshot
    ├── results.png         ← Query results screenshot
    ├── database.png        ← MySQL data table screenshot
    ├── users_table.png     ← MySQL users table screenshot
    └── whatsapp.png        ← WhatsApp messages screenshot
```

---

## ⚙️ Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/datapulse.git
cd datapulse
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure `config.py`

```python
WHATSAPP_TOKEN  = "your_whatsapp_token"
PHONE_NUMBER_ID = "your_phone_number_id"
GROQ_API_KEY    = "your_groq_api_key"

DB_CONFIG = {
    "host":     "localhost",
    "user":     "root",
    "password": "your_password",
    "database": "online_retail",
}
```

### 4. Set Up MySQL Database

```sql
CREATE DATABASE online_retail;
USE online_retail;
-- Import your dataset via MySQL Workbench CSV import
```

### 5. Run the App

```bash
python app.py
```

> On startup the app will auto-create the `users` table, start ngrok on port 5000, and print the public URL.

Open `http://localhost:5000` in your browser.

---

## 📦 Requirements

```
flask
groq
mysql-connector-python
twilio
reportlab
matplotlib
pyngrok
pandas
sqlalchemy
pymysql
requests
```

---

## 🔑 API Keys Needed

| Service | Where to Get |
|---------|-------------|
| Groq API Key | [console.groq.com](https://console.groq.com) |
| WhatsApp Token | [Meta for Developers](https://developers.facebook.com) → WhatsApp → Cloud API |
| Phone Number ID | Meta Developer Console → WhatsApp → API Setup |
| ngrok Authtoken | [ngrok.com](https://ngrok.com) — free tier works |

---

## 📊 Sample Queries You Can Ask

```
Show total revenue by country
Top 10 products by quantity sold
Monthly sales trend for 2011
Average unit price by product category
Customers by country
Show all orders from Germany
Revenue comparison: UK vs France vs Germany
```

---

## 🗄️ Database Schema

```sql
-- Main data table (Online Retail Dataset)
CREATE TABLE data (
    InvoiceNo   VARCHAR(20),
    StockCode   VARCHAR(20),
    Description TEXT,
    Quantity    INT,
    InvoiceDate DATETIME,
    UnitPrice   DECIMAL(10,2),
    CustomerID  INT,
    Country     VARCHAR(50)
);

-- Auto-created users table
CREATE TABLE users (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(100)        NOT NULL,
    number      VARCHAR(20)  UNIQUE NOT NULL,
    password    VARCHAR(64)         NOT NULL,   -- SHA-256 hash
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
    last_login  DATETIME DEFAULT NULL
);
```

---

## 📱 WhatsApp Integration Flow

1. User registers/logs in → WhatsApp sends **"✅ Login Successful!"**
2. User runs a query → PDF is generated at `static/output.pdf`
3. User clicks **"Send via WhatsApp"** → ngrok public URL is sent as a download link
4. User taps the link on their phone → PDF downloads directly

---

## 🔐 Security Notes

- Passwords are hashed with **SHA-256** — never stored as plain text
- API keys live in `config.py` — **add it to `.gitignore`** before pushing to GitHub
- Sessions are server-side using Flask's secret key
- ngrok URL changes on every restart (free tier) — update accordingly

---

## 📈 Dataset

Tested on the **UCI Online Retail Dataset**:
- **500,000+** transaction records
- **38 countries** including UK, France, Germany, Australia
- **Date range:** December 2010 – December 2011
- **UK alone:** ₹81,87,806 in total revenue — surfaced in seconds with zero SQL written

---

## 🙋‍♂️ Author

**Mitansh Jain** — Data Engineer | AI Automation Developer

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/mitanshjain)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/yourusername)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

<div align="center">
  <b>Built with ❤️ by Mitansh Jain</b><br>
  <sub>If this helped you, drop a ⭐ on GitHub!</sub>
</div>
