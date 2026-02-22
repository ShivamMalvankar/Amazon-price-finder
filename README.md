
# 📦 Amazon Price Tracker with Email Alerts

A Python-based automation tool that tracks the price of a product on Amazon and sends you an email notification when the price drops below your desired target.

---

## 🚀 Features

* 🔍 Scrapes product title and price from Amazon
* 📉 Monitors price against a user-defined target
* 📧 Sends instant email alerts when price drops
* 🔐 Uses environment variables for secure credential handling
* ⚡ Lightweight and easy to run
* 🧠 Uses `BeautifulSoup` for parsing and `requests` for fetching data

---

## 🛠️ Tech Stack

* Python 3.x
* `requests`
* `beautifulsoup4`
* `smtplib`
* `python-dotenv`

---

## 📂 Project Structure

```
├── main.py              # Main script
├── .env                 # Environment variables (not included in repo)
├── requirements.txt     # Dependencies
└── README.md            # Project documentation
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/amazon-price-tracker.git
cd amazon-price-tracker
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Create `.env` File

Create a `.env` file in the root directory and add:

```
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
SMTP_ADDRESS=smtp.gmail.com
```

> ⚠️ Use an **App Password** instead of your real email password (especially for Gmail).

---

### 4. Update Product URL

Modify the `URL` variable in the script:

```python
URL = "https://www.amazon.in/dp/YOUR_PRODUCT_ID"
```

---

### 5. Set Target Price

Inside `main()`:

```python
target_price = 3000
```

---

### ▶️ Run the Script

```bash
python main.py
```

---

## 📧 How It Works

1. Sends a request to the Amazon product page
2. Extracts:

   * Product title
   * Current price
3. Compares with your target price
4. If price ≤ target → sends email alert

---

## 🔐 Security Notes

* Never hardcode credentials
* Always use `.env` for sensitive data
* Add `.env` to `.gitignore`

---

## ⚠️ Limitations

* Amazon may block requests (anti-bot protection)
* HTML structure may change, breaking the scraper
* Not suitable for high-frequency scraping

---

## 💡 Future Improvements

* 📊 Add price history tracking
* 🌐 Web dashboard
* 🔔 Telegram/WhatsApp alerts
* ⏱️ Scheduled tracking with cron jobs
* 🛍️ Support for multiple products

---

## 🤝 Contributing

Feel free to fork this repo and submit pull requests!

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 🙌 Acknowledgements

* Amazon (for the product data)
* Python open-source community

---

