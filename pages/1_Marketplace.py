import html
import streamlit as st
from database import supabase
from style import apply_style

st.set_page_config(page_title="Marketplace", page_icon="🧵")
apply_style()
st.title("Marketplace")
st.caption("Discover skilled women and book their services.")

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

    st.markdown(
        """
        <style>
        [data-testid="stImage"] img {
            height: 190px; width: 100%; object-fit: cover; border-radius: 12px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(3)
    for i, item in enumerate(listings):
        with cols[i % 3]:
            with st.container(border=True):
                if item.get("image_url"):
                    st.image(item["image_url"])
                category_label = html.escape(item.get("category") or "")
                city_label = html.escape(", ".join(filter(None, [item.get("city"), item.get("country")])))
                st.markdown(
                    f"<span class='tag'>{category_label}</span> <span class='loc'>📍 {city_label}</span>",
                    unsafe_allow_html=True,
                )
                st.subheader(item["title"])
                price = item.get("price") or 0
                st.markdown(
                    f"<div class='price'>{html.escape(item.get('currency') or 'USD')} {price:,.0f} <span>starting price</span></div>",
                    unsafe_allow_html=True,
                )
                desc = item.get("description") or ""
                st.caption(desc[:90] + ("..." if len(desc) > 90 else ""))
                if st.button("View details", key=f"view_{item['id']}"):
                    st.session_state["selected_listing"] = item["id"]
                    st.switch_page("pages/3_Listing_Details.py")