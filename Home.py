import streamlit as st
from auth import sign_up, sign_in, sign_out
from database import supabase
from style import apply_style

st.set_page_config(page_title="Women Skills Platform", page_icon="🧵")
apply_style()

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
st.markdown(
    """
    <div class="hero">
        <div class="badge">A global marketplace for women's skills</div>
        <h1>Turn your skills into income.<br>Reach customers anywhere.</h1>
        <p>List your service in minutes, get discovered by customers around the world,
        and receive booking requests. Free for every woman entrepreneur.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns(3)
c1.metric("Skills listed", count_rows("listings", "status", "approved"))
c2.metric("Women sellers", count_rows("profiles", "role", "seller"))
c3.metric("Categories", 6)

# ---------- How it works ----------
st.markdown("## How it works")
st.markdown(
    """
    <div class="steps">
        <div class="step"><div class="num">1</div>
            <h3>Create your profile</h3>
            <p>Sign up as a seller and list your skill with photos and a starting price.</p></div>
        <div class="step"><div class="num">2</div>
            <h3>Get discovered</h3>
            <p>Customers search by skill, category and location to find you.</p></div>
        <div class="step"><div class="num">3</div>
            <h3>Receive requests</h3>
            <p>Buyers send booking requests and you manage them from your dashboard.</p></div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Why this platform ----------
st.markdown("## Built for women entrepreneurs")
st.markdown(
    """
    <div class="features">
        <div class="feature"><h3>Free to use</h3>
            <p>No fees, no setup costs. Start selling your skills today.</p></div>
        <div class="feature"><h3>Simple and safe</h3>
            <p>Easy listing in a few steps, with a trusted and community-focused space.</p></div>
        <div class="feature"><h3>Open to the world</h3>
            <p>Showcase your work to customers across cities and countries.</p></div>
    </div>
    """,
    unsafe_allow_html=True,
)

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
    st.markdown("## Get started")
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
            location = st.text_input("City / Country")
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