import streamlit as st

st.set_page_config(page_title="Women Skills Platform", page_icon="🧵")
st.logo("assets/logo.svg")
pages = [
    st.Page("views/home.py", title="Home", icon=":material/home:", default=True),
    st.Page("pages/1_Marketplace.py", title="Marketplace", icon=":material/storefront:"),
    st.Page("pages/2_Add_Listing.py", title="Add Listing", icon=":material/add_circle:"),
    st.Page("pages/3_Listing_Details.py", title="Listing Details", icon=":material/article:"),
    st.Page("pages/4_Dashboard.py", title="Dashboard", icon=":material/dashboard:"),
]

navigation = st.navigation(pages, position="top")
navigation.run()