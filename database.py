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


def _client():
    # Har user ke browser session ka apna alag Supabase connection
    if "_supabase_client" not in st.session_state:
        st.session_state["_supabase_client"] = create_client(
            _get("SUPABASE_URL"), _get("SUPABASE_KEY")
        )
    return st.session_state["_supabase_client"]


class _SupabaseProxy:
    def __getattr__(self, name):
        return getattr(_client(), name)


# Baqi sab files pehle ki tarah `from database import supabase` hi use karengi
supabase = _SupabaseProxy()