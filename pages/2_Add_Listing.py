import uuid
import streamlit as st
from database import supabase
from style import apply_style

st.set_page_config(page_title="Add Listing", page_icon="🧵")
apply_style()
st.title("Add your skill")

user = st.session_state.get("user")
if not user:
    st.warning("Please log in from the Home page first.")
    st.stop()

profile = supabase.table("profiles").select("role").eq("id", user.id).execute().data
if not profile or profile[0]["role"] != "seller":
    st.info("Only sellers can add listings. Please sign up with a seller account.")
    st.stop()

CATEGORIES = ["Food", "Crafts", "Tutoring", "Design", "Beauty", "Other"]
CURRENCIES = ["USD", "EUR", "GBP", "PKR", "INR", "AED", "SAR", "CAD", "AUD"]
MAX_PHOTO_MB = 5

with st.form("listing_form", clear_on_submit=True):
    title = st.text_input("Title", placeholder="e.g. Custom Cakes and Cupcakes")
    category = st.selectbox("Category", CATEGORIES)
    description = st.text_area("Description", placeholder="Describe your skill or service")
    col_city, col_country = st.columns(2)
    city = col_city.text_input("City")
    country = col_country.text_input("Country")
    col_price, col_currency = st.columns([2, 1])
    price = col_price.number_input("Starting price", min_value=0, step=10)
    currency = col_currency.selectbox("Currency", CURRENCIES)
    photo = st.file_uploader("Photo of your work", type=["jpg", "jpeg", "png"])
    submitted = st.form_submit_button("Publish Listing")

if submitted:
    if not title.strip() or not description.strip() or not city.strip() or not country.strip():
        st.error("Title, description, city and country are required.")
    elif price <= 0:
        st.error("Please enter a price greater than 0.")
    elif photo and photo.size > MAX_PHOTO_MB * 1024 * 1024:
        st.error(f"Photo must be smaller than {MAX_PHOTO_MB} MB.")
    else:
        try:
            image_url = None
            if photo:
                ext = photo.name.split(".")[-1].lower()
                path = f"{user.id}/{uuid.uuid4()}.{ext}"
                supabase.storage.from_("listing-images").upload(
                    path, photo.getvalue(), {"content-type": photo.type}
                )
                image_url = supabase.storage.from_("listing-images").get_public_url(path)

            supabase.table("listings").insert({
                "user_id": user.id,
                "title": title.strip(),
                "category": category,
                "description": description.strip(),
                "city": city.strip(),
                "country": country.strip(),
                "price": price,
                "currency": currency,
                "image_url": image_url,
            }).execute()
            st.success("Your listing is published! You can see it on the Marketplace page.")
        except Exception as e:
            st.error(f"Could not publish listing: {e}")