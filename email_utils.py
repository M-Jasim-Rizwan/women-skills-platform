import smtplib
import streamlit as st
from email.message import EmailMessage


def _send(msg):
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(st.secrets["EMAIL_SENDER"], st.secrets["EMAIL_APP_PASSWORD"])
        server.send_message(msg)


def send_confirmation_email(buyer_email, buyer_name, listing_title, seller_name, preferred_date):
    msg = EmailMessage()
    msg["Subject"] = f"Request Confirmation: {listing_title}"
    msg["From"] = st.secrets["EMAIL_SENDER"]
    msg["To"] = buyer_email
    msg.set_content(
        f"Hi {buyer_name},\n\n"
        f"Thank you for your request on Women Skills Marketplace.\n\n"
        f"Listing: {listing_title}\n"
        f"Seller: {seller_name}\n"
        f"Preferred date: {preferred_date}\n\n"
        f"The seller will contact you soon.\n"
    )
    try:
        _send(msg)
        return True
    except Exception as e:
        st.warning(f"Request saved, but the confirmation email could not be sent: {e}")
        return False


def send_seller_notification(seller_email, seller_name, listing_title, buyer_name, buyer_contact, message, preferred_date):
    msg = EmailMessage()
    msg["Subject"] = f"New request for your listing: {listing_title}"
    msg["From"] = st.secrets["EMAIL_SENDER"]
    msg["To"] = seller_email
    msg.set_content(
        f"Hi {seller_name},\n\n"
        f"You have a new request on Women Skills Marketplace.\n\n"
        f"Listing: {listing_title}\n"
        f"Buyer: {buyer_name}\n"
        f"Contact: {buyer_contact}\n"
        f"Preferred date: {preferred_date}\n"
        f"Message: {message or '(no message)'}\n\n"
        f"Please contact the buyer soon.\n"
    )
    try:
        _send(msg)
        return True
    except Exception:
        return False