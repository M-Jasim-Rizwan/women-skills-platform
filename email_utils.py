import smtplib
import streamlit as st
from email.message import EmailMessage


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
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(st.secrets["EMAIL_SENDER"], st.secrets["EMAIL_APP_PASSWORD"])
            server.send_message(msg)
        return True
    except Exception as e:
        st.warning(f"Request saved, but the confirmation email could not be sent: {e}")
        return False