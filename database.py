import os
import streamlit as st
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()


def _get(name):
    value = os.getenv(name)
    if value:
        return value
    try:
        return st.secrets[name]
    except Exception:
        return None


supabase = create_client(_get("SUPABASE_URL"), _get("SUPABASE_KEY"))