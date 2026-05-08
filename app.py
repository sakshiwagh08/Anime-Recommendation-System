import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AnimeFlix",
    page_icon="🎬",
    layout="wide"
)

# ---------------- LOAD DATA ----------------
anime = pd.read_csv("top_anime_dataset.csv")

anime = anime[['title', 'genres', 'score']]

anime = anime.dropna()

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

/* Background */
.stApp {
    background-color: #050816;
    color: white;
}

/* Hide Streamlit Default UI */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Logo */
.logo {
    color: #E879F9;
    font-size: 42px;
    font-weight: bold;
    margin-bottom: 25px;
}

/* Search Title */
.search-title {
    font-size: 35px;
    font-weight: bold;
    margin-top: 20px;
    margin-bottom: 20px;
    color: white;
}

/* Search Box */
div[data-baseweb="input"] {
    border: 2px solid #A855F7 !important;
    border-radius: 18px !important;
    box-shadow: 0 0 20px rgba(168,85,247,0.5);
}

/* Button */
.stButton > button {
    background: linear-gradient(90deg,#9333EA,#C084FC);
    color: white;
    border: none;
    border-radius: 14px;
    padding: 12px 28px;
    font-size: 18px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton > button:hover {
    transform: scale(1.05);
    box-shadow: 0 0 25px rgba(168,85,247,0.8);
}

/* Section Title */
.section-title {
    font-size: 34px;
    font-weight: bold;
    margin-top: 40px;
    margin-bottom: 20px;
    color: white;
}

/* Anime Image Hover */
.stImage img {
    border-radius: 18px;
    transition: 0.4s ease;
}

.stImage img:hover {
    transform: scale(1.03);
    box-shadow: 0 0 30px rgba(168,85,247,0.8);
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOGO ----------------
st.markdown(
    '<div class="logo">🎬 AnimeFlix</div>',
    unsafe_allow_html=True
)

# ---------------- HERO SECTION ----------------
st.markdown("""
<div style="
background-image:url('https://images.unsplash.com/photo-1578632767115-351597cf2477');
height:420px;
background-size:cover;
background-position:center;
border-radius:20px;
position:relative;
margin-bottom:40px;
">

<div style="
position:absolute;
top:90px;
left:60px;
width:40%;
">

<h1 style="
font-size:58px;
font-weight:bold;
color:white;
line-height:1.1;
margin-bottom:20px;
">
Discover Amazing Anime
</h1>

<p style="
font-size:18px;
color:#E5E7EB;
line-height:1.8;
margin-bottom:25px;
">
Explore trending anime, discover hidden gems,
and get intelligent recommendations based on genres.
Your anime journey starts here.
</p>

<div style="
background:linear-gradient(90deg,#9333EA,#C084FC);
padding:14px 28px;
border-radius:12px;
display:inline-block;
font-weight:bold;
color:white;
font-size:18px;
">
✨ Start Watching
</div>

</div>

</div>
""", unsafe_allow_html=True)

# ---------------- SEARCH SECTION ----------------
st.markdown(
    '<div class="search-title">🔍 Search Anime</div>',
    unsafe_allow_html=True
)

anime_name = st.text_input(
    "",
    placeholder="Try: Death Note, Naruto, One Piece"
)

# ---------------- RECOMMENDATION SYSTEM ----------------
if st.button("✨ Recommend"):

    anime_name = anime_name.lower()

    titles = anime['title'].str.lower()

    if anime_name not in titles.values:

        st.error("Anime not found.")

    else:

        selected_anime = anime[titles == anime_name].iloc[0]

        selected_genres = selected_anime['genres']

        recommendations = anime[
            anime['genres'].str.contains(
                selected_genres.split(',')[0],
                case=False,
                na=False
            )
        ]

        recommendations = recommendations[
            recommendations['title'].str.lower() != anime_name
        ]

        recommendations = recommendations.sort_values(
            by='score',
            ascending=False
        )

        st.markdown(
            '<div class="section-title">🔥 Recommended Anime</div>',
            unsafe_allow_html=True
        )

        top_6 = recommendations.head(6)

        anime_posters = [
            "https://cdn.myanimelist.net/images/anime/10/47347.jpg",
            "https://cdn.myanimelist.net/images/anime/5/73199.jpg",
            "https://cdn.myanimelist.net/images/anime/3/40451.jpg",
            "https://cdn.myanimelist.net/images/anime/1286/99889.jpg",
            "https://cdn.myanimelist.net/images/anime/10/47347.jpg",
            "https://cdn.myanimelist.net/images/anime/6/73245.jpg"
        ]

        cols = st.columns(3)

        for idx, (_, row) in enumerate(top_6.iterrows()):

            with cols[idx % 3]:

                st.image(
                    anime_posters[idx % len(anime_posters)],
                    use_container_width=True
                )

                st.markdown(
                    f"""
<div style="
background-color:#111827;
padding:15px;
border-radius:0 0 18px 18px;
margin-bottom:25px;
border:1px solid #A855F7;
box-shadow:0 0 20px rgba(168,85,247,0.3);
">

<h3 style="color:white;">
🎬 {row['title']}
</h3>

<p style="color:#FACC15;font-weight:bold;">
⭐ Rating: {row['score']}
</p>

<p style="color:#D8B4FE;">
🎭 {row['genres']}
</p>

</div>
""",
                    unsafe_allow_html=True
                )