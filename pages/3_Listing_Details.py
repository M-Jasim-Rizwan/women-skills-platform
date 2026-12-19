from datetime import date

import streamlit as st
from database import supabase
from style import apply_style

st.set_page_config(page_title="Listing Details", page_icon="🧵")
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
seller = supabase.table("profiles").select("full_name, location, bio").eq("id", item["user_id"]).execute().data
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
    buyer_contact = st.text_input("Your phone number or email")
    message = st.text_area("Message", placeholder="Tell the seller what you need")
    preferred_date = st.date_input("Preferred date", min_value=date.today())
    submitted = st.form_submit_button("Send Request")

if submitted:
    if not buyer_name.strip() or not buyer_contact.strip():
        st.error("Your name and contact details are required.")
    elif len(buyer_contact.strip()) < 5:
        st.error("Please enter a valid phone number or email.")
    elif len(message) > 1000:
        st.error("Message must be 1000 characters or less.")
    else:
        try:
            supabase.table("inquiries").insert({
                "listing_id": item["id"],
                "buyer_name": buyer_name.strip(),
                "buyer_contact": buyer_contact.strip(),
                "message": message.strip(),
                "preferred_date": preferred_date.isoformat(),
            }, returning="minimal").execute()
            st.success("Your request has been sent! The seller will contact you soon.")
        except Exception as e:
            st.error(f"Could not send your request: {e}")