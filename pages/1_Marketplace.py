import streamlit as st
from database import supabase

st.set_page_config(page_title="Marketplace", page_icon="🛍️")
st.title("🛍️ Marketplace")

CATEGORIES = ["All", "Food", "Crafts", "Tutoring", "Design", "Beauty", "Other"]

col1, col2, col3 = st.columns([2, 1, 1])
search = col1.text_input("Search", placeholder="e.g. cake, stitching, math")
category = col2.selectbox("Category", CATEGORIES)
city = col3.text_input("City")

query = (
    supabase.table("listings")
    .select("*")
    .eq("status", "approved")
    .order("created_at", desc=True)
)
if category != "All":
    query = query.eq("category", category)
if city.strip():
    query = query.ilike("city", f"%{city.strip()}%")
if search.strip():
    term = search.strip().replace(",", " ").replace("(", " ").replace(")", " ")
    query = query.or_(f"title.ilike.%{term}%,description.ilike.%{term}%")

try:
    listings = query.execute().data
except Exception as e:
    st.error(f"Could not load listings: {e}")
    st.stop()

if not listings:
    st.info("No listings found. Try a different search or filter.")
else:
    st.caption(f"{len(listings)} listing(s) found")
    cols = st.columns(3)
    for i, item in enumerate(listings):
        with cols[i % 3]:
            with st.container(border=True):
                if item.get("image_url"):
                    st.image(item["image_url"])
                st.subheader(item["title"])
                st.caption(f"{item.get('category', '')} • {item.get('city', '')}")
                st.write(f"**Starting from Rs. {(item.get('price') or 0):,.0f}**")
                st.write(item.get("description", ""))
                if st.button("View details", key=f"view_{item['id']}"):
                   st.session_state["selected_listing"] = item["id"]
                   st.switch_page("pages/3_Listing_Details.py")