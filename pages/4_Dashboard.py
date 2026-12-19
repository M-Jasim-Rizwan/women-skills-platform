import streamlit as st
from database import supabase
from style import apply_style

st.set_page_config(page_title="Seller Dashboard", page_icon="🧵")
apply_style()
st.title("Seller Dashboard")

user = st.session_state.get("user")
if not user:
    st.warning("Please log in from the Home page first.")
    st.stop()

profile = supabase.table("profiles").select("role").eq("id", user.id).execute().data
if not profile or profile[0]["role"] != "seller":
    st.info("The dashboard is only available for sellers.")
    st.stop()

# ---------- My listings ----------
try:
    my_listings = (
        supabase.table("listings")
        .select("*")
        .eq("user_id", user.id)
        .order("created_at", desc=True)
        .execute()
        .data
    )
except Exception as e:
    st.error(f"Could not load your listings: {e}")
    st.stop()

st.subheader("My Listings")
st.caption(f"{len(my_listings)} listing(s)")

if not my_listings:
    st.info("You have not added any listings yet. Go to the Add Listing page to create one.")
else:
    for item in my_listings:
        with st.container(border=True):
            col_img, col_info = st.columns([1, 3])
            with col_img:
                if item.get("image_url"):
                    st.image(item["image_url"])
            with col_info:
                st.subheader(item["title"])
                st.caption(f"{item.get('category', '')} • {', '.join(filter(None, [item.get('city'), item.get('country')]))}")
                st.write(f"Starting from {item.get('currency') or 'USD'} {(item.get('price') or 0):,.0f}")

                with st.popover("Delete"):
                    st.write("Are you sure you want to delete this listing?")
                    if st.button("Yes, delete", key=f"confirm_{item['id']}"):
                        try:
                            supabase.table("listings").delete().eq("id", item["id"]).execute()
                            st.rerun()
                        except Exception as e:
                            st.error(f"Could not delete the listing: {e}")
                    
# ---------- Incoming inquiries ----------
st.divider()
st.subheader("Incoming Inquiries")

listing_ids = [item["id"] for item in my_listings]
listing_titles = {item["id"]: item["title"] for item in my_listings}

if not listing_ids:
    st.info("Inquiries will appear here once you have added a listing.")
else:
    try:
        inquiries = (
            supabase.table("inquiries")
            .select("*")
            .in_("listing_id", listing_ids)
            .order("created_at", desc=True)
            .execute()
            .data
        )
    except Exception as e:
        st.error(f"Could not load inquiries: {e}")
        st.stop()

    st.caption(f"{len(inquiries)} inquiry(ies)")

    if not inquiries:
        st.info("No inquiries yet. They will show up here when a buyer contacts you.")
    else:
        for inq in inquiries:
            with st.container(border=True):
                title = listing_titles.get(inq["listing_id"], "a listing")
                st.write(f"**{inq['buyer_name']}** is interested in **{title}**")
                st.write(f"📞 Contact: {inq['buyer_contact']}")
                if inq.get("preferred_date"):
                    st.write(f"📅 Preferred date: {inq['preferred_date']}")
                if inq.get("message"):
                    st.write(f"💬 {inq['message']}")
                st.caption(f"Received: {inq['created_at'][:10]} • Status: {inq['status']}")

                if inq["status"] == "new":
                    if st.button("Mark as contacted", key=f"contacted_{inq['id']}"):
                        try:
                            supabase.table("inquiries").update({"status": "contacted"}).eq("id", inq["id"]).execute()
                            st.rerun()
                        except Exception as e:
                            st.error(f"Could not update the status: {e}")