import os
import requests
from dotenv import load_dotenv
import streamlit as st

# Load API key
load_dotenv()
TOKEN = os.getenv("TMDB_BEARER")
HEADERS = {"accept": "application/json", "Authorization": f"Bearer {TOKEN}"}
POSTER_BASE = "https://image.tmdb.org/t/p/w342"

st.set_page_config(page_title="Movie Rec", page_icon="🎬", layout="centered")
st.title("🎬 Movie Rec — MVP")

url = "https://api.themoviedb.org/3/trending/movie/week"

# Make request with basic error output
resp = requests.get(url, headers=HEADERS, timeout=20)
if not resp.ok:
    st.error(f"HTTP {resp.status_code}")
    st.text(resp.text)     # show TMDB error message (e.g., 401 if bad token)
    st.stop()

data = resp.json().get("results", [])

recTab, ratingsTab, watchlistTab = st.tabs(["Recommendations", "My Ratings", "Watchlist"])

with recTab:
    with st.container():
        if data:
            m = data[0]
            st.subheader(m.get("title", "Untitled"))
            if m.get("poster_path"):
                st.image(POSTER_BASE + m["poster_path"], use_container_width=True)
            st.write(m.get("overview") or "_No overview available._")
        else:
            st.error("No movies found.")
    with st.container():
        col1, col2, col3 = st.columns([3, 3, 3])

        with col1:
            st.button("Ignore")

        with col2: 
            st.button("Rate")

        with col3:
            st.button("Add to Watchlist")

