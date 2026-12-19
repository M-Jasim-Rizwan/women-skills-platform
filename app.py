import streamlit as st
from auth import sign_up, sign_in, sign_out

st.set_page_config(page_title="Women Skills Platform", page_icon="🧵")
st.title("🧵 Women Skills Business Platform")

if "user" not in st.session_state:
    st.session_state["user"] = None

if st.session_state["user"]:
    st.success(f"Welcome! You are logged in as {st.session_state['user'].email}")
    if st.button("Logout"):
        sign_out()
        st.session_state["user"] = None
        st.rerun()
else:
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