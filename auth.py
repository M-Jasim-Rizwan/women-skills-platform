from database import supabase


def sign_up(email, password, full_name, role, location):
    res = supabase.auth.sign_up({"email": email, "password": password})
    user = res.user
    if user is None:
        raise Exception("Signup failed")
    supabase.table("profiles").insert({
        "id": user.id,
        "full_name": full_name,
        "role": role,
        "location": location,
        "email": email,
    }).execute()
    return user


def sign_in(email, password):
    res = supabase.auth.sign_in_with_password({"email": email, "password": password})
    return res.user


def sign_out():
    supabase.auth.sign_out()