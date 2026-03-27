import streamlit as st
import requests

# 🔑 Your YouTube API key
YOUTUBE_API_KEY = "AIzaSyAQBSEHOHhNn2MXKD357XgHNFtXPgI5i4w"

def get_youtube_video(query):
    url = "https://www.googleapis.com/youtube/v3/search"
    params = {
        "part": "snippet",
        "q": query,
        "key": 'AIzaSyAQBSEHOHhNn2MXKD357XgHNFtXPgI5i4w',
        "type": "video",
        "maxResults": 1
    }
    response = requests.get(url, params=params)
    data = response.json()
    if "items" in data and len(data["items"]) > 0:
        video_id = data["items"][0]["id"]["videoId"]
        title = data["items"][0]["snippet"]["title"]
        video_url = f"https://www.youtube.com/watch?v={video_id}"
        return title, video_url
    else:
        return None, None

# ---------------- Streamlit UI ----------------
st.set_page_config(page_title="Code Mate-An AI Powered DSA Buddy", page_icon="🎓", layout="wide")

# CSS for full-page black background with many particles
st.markdown("""
<style>
body {
    margin: 0;
    height: 100vh;
    background: #000000;
    overflow: hidden;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    color: #ffffff;
}

/* Particle animation */
@keyframes float {
  0% { transform: translateY(0) translateX(0); opacity:1.0; }
  50% { transform: translateY(-25px) translateX(20px); opacity: 1.0; }
  100% { transform: translateY(0) translateX(0); opacity: 1.0; }
}

.particle {
    position: absolute;
    border-radius: 50%;
    background-color: #111;  /* very dark gray */
    opacity: 0.02;
    animation: float linear infinite;
    filter: blur(8px);
}

/* Generate many particles with different sizes, positions, and speeds */
""" + "\n".join([
f".particle:nth-child({i}) {{ width: {10+i*3}px; height: {10+i*3}px; top: {i*4 % 100}%; left: {i*7 % 100}%; animation-duration: {10+i%10}s; }}"
for i in range(1, 50)
]) + """
</style>

<!-- 50 particles -->
""" + "\n".join(["<div class='particle'></div>" for _ in range(1, 50)]) , unsafe_allow_html=True)

# Title
st.markdown("<h1 style='text-align:center;color:#b399ff;'>Code Mate-An AI Powered DSA Buddy</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:#cba3ff;'>Type a DSA topic and get a relevant YouTube video!</p>", unsafe_allow_html=True)

# Input
user_input = st.text_input("", placeholder="e.g., linked list, stack, queue")

if st.button("Get Video"):
    if user_input.strip() != "":
        title, video_url = get_youtube_video(user_input)
        if title and video_url:
            st.markdown(f"""
            <div class="card">
                <h3> {title}</h3>
                <p>🔗 <a href="{video_url}" target="_blank" style="color:#cba3ff;">Watch on YouTube</a></p>
                <iframe width="100%" height="315" src="https://www.youtube.com/embed/{video_url.split('=')[-1]}" 
                frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.warning("❌ Sorry, no video found for this topic.")
    else:
        st.warning("Please type a topic first!")
