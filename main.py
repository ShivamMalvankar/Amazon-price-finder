from bs4 import BeautifulSoup
import requests
import smtplib
import os
from dotenv import load_dotenv
from email.message import EmailMessage


load_dotenv()

URL = "https://www.amazon.in/dp/B0F4K8KZS8"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/121.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-IN,en;q=0.9"
}


def send_email(product_title, product_price):
    msg = EmailMessage()
    msg["Subject"] = "Amazon Price Alert!"
    msg["From"] = os.environ["EMAIL_ADDRESS"]
    msg["To"] = os.environ["EMAIL_ADDRESS"]

    msg.set_content(
        f"""
Amazon Price Alert 

Product: {product_title}
Current Price: ₹{product_price}

The price is below your target. Buy now!
"""
    )

    with smtplib.SMTP(os.environ["SMTP_ADDRESS"], 587) as connection:
        connection.starttls()
        connection.login(
            os.environ["EMAIL_ADDRESS"],
            os.environ["EMAIL_PASSWORD"]
        )
        connection.send_message(msg)

    print("Email sent successfully")


def get_product_details():
    session = requests.Session()
    response = session.get(URL, headers=HEADERS)

    soup = BeautifulSoup(response.text, "html.parser")

    title_tag = soup.find("span", id="productTitle")
    price_tag = soup.find("span", class_="a-price-whole")

    if title_tag is None or price_tag is None:
        print("Amazon blocked the request")
        return None, None

    title = title_tag.get_text(strip=True)
    price_text = price_tag.get_text().replace(",", "").strip()
    price = float(price_text)

    return title, price


def main():
    title, price = get_product_details()

    if title is None:
        return

    print(f"Product: {title}")
    print(f"Current Price: ₹{price}")

    target_price = 3000

    if price <= target_price:
        send_email(title, price)
    else:
        print("Price has not dropped yet")


if __name__ == "__main__":
    main()
