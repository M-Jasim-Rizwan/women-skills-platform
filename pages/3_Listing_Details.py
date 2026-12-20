from datetime import date

import streamlit as st
from database import supabase
from style import apply_style
from email_utils import send_confirmation_email, send_seller_notification


apply_style()

listing_id = st.session_state.get("selected_listing")

if not listing_id:
    st.info("Please choose a listing from the Marketplace first.")
    if st.button("Go to Marketplace"):
        st.switch_page("pages/1_Marketplace.py")
    st.stop()

try:
    rows = supabase.table("listings").select("*").eq("id", listing_id).execute().data
except Exception as e:
    st.error(f"Could not load this listing: {e}")
    st.stop()

if not rows:
    st.error("This listing was not found.")
    st.stop()

item = rows[0]

if st.button("← Back to Marketplace"):
    st.switch_page("pages/1_Marketplace.py")

# ---------- Listing details ----------
st.title(item["title"])
st.caption(f"{item.get('category', '')} • {', '.join(filter(None, [item.get('city'), item.get('country')]))}")

if item.get("image_url"):
    st.image(item["image_url"])

st.subheader(f"Starting from {item.get('currency') or 'USD'} {(item.get('price') or 0):,.0f}")
st.write(item.get("description", ""))

# ---------- Seller info ----------
seller = supabase.table("profiles").select("full_name, location, bio, email").eq("id", item["user_id"]).execute().data
if seller:
    st.divider()
    st.subheader("About the seller")
    st.write(f"**{seller[0]['full_name']}**")
    if seller[0].get("location"):
        st.caption(seller[0]["location"])
    if seller[0].get("bio"):
        st.write(seller[0]["bio"])

# ---------- Inquiry form ----------
st.divider()
st.subheader("Send a booking or inquiry request")

with st.form("inquiry_form", clear_on_submit=True):
    buyer_name = st.text_input("Your name")
    buyer_email = st.text_input("Your email (for confirmation)")
    buyer_phone = st.text_input("Your phone number (optional)")
    message = st.text_area("Message", placeholder="Tell the seller what you need")
    preferred_date = st.date_input("Preferred date", min_value=date.today())
    submitted = st.form_submit_button("Send Request")

if submitted:
    if not buyer_name.strip() or not buyer_email.strip():
        st.error("Your name and email are required.")
    elif "@" not in buyer_email or "." not in buyer_email:
        st.error("Please enter a valid email address.")
    elif len(message) > 1000:
        st.error("Message must be 1000 characters or less.")
    else:
        contact = buyer_email.strip()
        if buyer_phone.strip():
            contact += f" | {buyer_phone.strip()}"
        try:
            supabase.table("inquiries").insert({
                "listing_id": item["id"],
                "buyer_name": buyer_name.strip(),
                "buyer_contact": contact,
                "message": message.strip(),
                "preferred_date": preferred_date.isoformat(),
            }, returning="minimal").execute()
            st.success("Your request has been sent! The seller will contact you soon.")

            seller_name = seller[0]["full_name"] if seller else "the seller"
            date_text = preferred_date.strftime("%d %b %Y")

            send_confirmation_email(
                buyer_email.strip(),
                buyer_name.strip(),
                item["title"],
                seller_name,
                date_text,
            )

            if seller and seller[0].get("email"):
                send_seller_notification(
                    seller[0]["email"],
                    seller_name,
                    item["title"],
                    buyer_name.strip(),
                    contact,
                    message.strip(),
                    date_text,
                )
        except Exception as e:
            st.error(f"Could not send your request: {e}")