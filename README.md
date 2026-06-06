# Crypto Market Data & Analytics Application

## Overview

This project is a Crypto Market Data & Analytics Application developed using React.js and FastAPI.

The application collects cryptocurrency market data from CoinGecko API, stores it in SQLite database, and provides analytical insights through interactive dashboards, charts, and reports.

---

# Technology Stack

## Frontend

* React.js
* Vite
* Axios
* Recharts
* CSS3

## Backend

* Python 3.13+
* FastAPI
* SQLAlchemy
* Pandas
* Alembic
* SQLite

## External APIs

* CoinGecko API

---

# Features

## Dashboard

* Total Market Cap
* Total Volume (24h)
* Total Coins
* Average 24h Change
* Top Gainers
* Market Analytics

## Coin Details

* Coin Information
* Coin Logo & Symbol
* Current Price
* Market Cap
* Trading Volume
* Circulating Supply
* Market Rank

## Historical Analytics

* Historical Price Charts
* Price Trend Analysis
* Market Statistics
* Coin Performance Tracking

## Analytics

* Market Insights
* Historical Trends
* Performance Reports

---

# Backend Project Structure

```text
CRYPTO/

├── alembic/
│
├── app/
│   ├── api/
│   │   ├── analytics.py
│   │   ├── market.py
│   │   └── strategy.py
│   │
│   ├── database/
│   │   ├── db.py
│   │   └── models.py
│   │
│   ├── scheduler/
│   │   ├── jobs.py
│   │   └── __init__.py
│   │
│   └── services/
│       └── coingecko.py
│
├── main.py
├── requirements.txt
├── crypto.db
├── alembic.ini
└── data.json
```

---

# Frontend Project Structure

```text
crypto_client/

├── public/
│
├── src/
│   ├── assets/
│   │
│   ├── Dashboard.jsx
│   ├── CoinDetails.jsx
│   ├── Analytics.jsx
│   ├── Piechart.jsx
│   ├── Sidebar.jsx
│   ├── PriceChart.jsx
│   │
│   ├── Dashboard.css
│   ├── CoinDetails.css
│   ├── Analytics.css
│   ├── Piechart.css
│   ├── Sidebar.css
│   ├── PriceChart.css
│   │
│   ├── formatNumber.js
│   ├── App.jsx
│   └── main.jsx
│
├── package.json
├── vite.config.js
└── README.md
```

---

# Backend Setup

## Clone Repository

```bash
[git clone <backend-repository-url>](https://github.com/Abilash-11/crypto-dashboard-backend.git

)
```

```bash
cd CRYPTO
```

---

## Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Database

This project uses SQLite database.

Database file:

```text
crypto.db
```

No additional database installation is required.

---

## Run Backend Server

```bash
uvicorn main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

# Frontend Setup

## Clone Repository

```bash
[git clone <frontend-repository-url>
](https://github.com/Abilash-11/crypto-dashboard-react.git

)```

```bash
cd crypto_client
```

---

## Install Dependencies

```bash
npm install
```

---

## Run Frontend

```bash
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

---

# API Endpoints

## Dashboard

```text
GET /dashboard
```

## Coin Details

```text
GET /getdata
```

## Analytics

```text
GET /analytics
```

## Strategy

```text
GET /strategy
```

---

# How To Run Complete Application

## Step 1

Start Backend

```bash
cd CRYPTO

venv\Scripts\activate

uvicorn main:app --reload
```

---

## Step 2

Start Frontend

```bash
cd crypto_client

npm install

npm run dev
```

---

## Step 3

Open Browser

```text
http://localhost:5173
```

---

# GitHub Repositories

## Frontend Repository

[<ADD_FRONTEND_GITHUB_LINK>](https://github.com/Abilash-11/crypto-dashboard-react.git)

## Backend Repository

[<ADD_BACKEND_GITHUB_LINK>](https://github.com/Abilash-11/crypto-dashboard-backend.git

)

---

# Developed By

Abilash R

Python Backend Developer

Experience: 2+ Years

Technologies:

* Python
* FastAPI
* Django
* React.js
* SQLAlchemy
* PostgreSQL
* SQLite

---

# Thank You

Thank you for reviewing this technical assignment.

Please feel free to contact me if any clarification or additional information is required.
