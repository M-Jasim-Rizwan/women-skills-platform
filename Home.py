import streamlit as st
from auth import sign_up, sign_in, sign_out
from database import supabase

st.set_page_config(page_title="Women Skills Platform", page_icon="🧵")

if "user" not in st.session_state:
    st.session_state["user"] = None


def count_rows(table, column=None, value=None):
    try:
        q = supabase.table(table).select("id", count="exact")
        if column:
            q = q.eq(column, value)
        return q.execute().count or 0
    except Exception:
        return 0


# ---------- Hero ----------
st.title("🧵 Women Skills Business Platform")
st.subheader("Turn your skills into a small business, for free.")
st.write(
    "A simple and safe place where talented women showcase their work "
    "and customers can discover, contact and book them."
)

c1, c2 = st.columns(2)
c1.metric("Skills listed", count_rows("listings", "status", "approved"))
c2.metric("Women sellers", count_rows("profiles", "role", "seller"))

# ---------- How it works ----------
st.divider()
st.subheader("How it works")
h1, h2, h3 = st.columns(3)
with h1:
    st.markdown("### 1. Create a profile")
    st.write("Sign up as a seller and list your skill with photos and a starting price.")
with h2:
    st.markdown("### 2. Get discovered")
    st.write("Customers search by skill, category and city to find you.")
with h3:
    st.markdown("### 3. Receive requests")
    st.write("Buyers send booking requests and you see them on your dashboard.")

st.divider()

# ---------- Logged in ----------
if st.session_state["user"]:
    user = st.session_state["user"]
    profile = supabase.table("profiles").select("full_name, role").eq("id", user.id).execute().data
    name = profile[0]["full_name"] if profile else user.email
    role = profile[0]["role"] if profile else "buyer"

    st.success(f"Welcome, {name}!")

    st.page_link("pages/1_Marketplace.py", label="Browse the Marketplace", icon="🛍️")
    if role == "seller":
        st.page_link("pages/2_Add_Listing.py", label="Add a new listing", icon="➕")
        st.page_link("pages/4_Dashboard.py", label="Open my dashboard", icon="📊")

    if st.button("Logout"):
        sign_out()
        st.session_state["user"] = None
        st.rerun()

# ---------- Logged out ----------
else:
    st.subheader("Get started")
    tab1, tab2 = st.tabs(["Login", "Sign Up"])

    with tab1:
        with st.form("login_form"):
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login")
        if submitted:
            if not email or not password:
                st.error("Please enter both email and password.")
            else:
                try:
                    st.session_state["user"] = sign_in(email, password)
                    st.rerun()
                except Exception as e:
                    st.error(f"Login failed: {e}")

    with tab2:
        with st.form("signup_form"):
            full_name = st.text_input("Full Name")
            email2 = st.text_input("Email", key="signup_email")
            password2 = st.text_input("Password (minimum 6 characters)", type="password", key="signup_pass")
            role = st.selectbox(
                "I am a",
                ["seller", "buyer"],
                format_func=lambda r: "Seller (I offer a skill or service)" if r == "seller" else "Buyer (I want to find services)",
            )
            location = st.text_input("City / Area")
            submitted2 = st.form_submit_button("Create Account")
        if submitted2:
            if not full_name or not email2 or not password2:
                st.error("Name, email and password are required.")
            elif len(password2) < 6:
                st.error("Password must be at least 6 characters long.")
            else:
                try:
                    st.session_state["user"] = sign_up(email2, password2, full_name, role, location)
                    st.rerun()
                except Exception as e:
                    st.error(f"Sign up failed: {e}")