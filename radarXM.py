import streamlit as st
import urllib.parse

# 1. AYARLAR
st.set_page_config(page_title="RadarX", page_icon="🎯", layout="wide")

# 2. MOBİL TIKLAMA DOSTU CSS
st.markdown("""
    <style>
    /* Menüleri gizle */
    #MainMenu, footer, header {visibility: hidden;}
    .stApp {background: #0d0d15;}

    /* Butonların mobilde tıklanmasını engelleyen çakışmaları çöz */
    .stButton button {
        width: 100% !important;
        height: 60px !important; /* Daha büyük tıklama alanı */
        border-radius: 12px !important;
        font-weight: bold !important;
        font-size: 18px !important;
        margin-bottom: 10px !important;
        z-index: 9999 !important; /* En üst katmana al */
    }

    /* Kart stilini butonun arkasında kalacak şekilde ayarla */
    .store-label {
        color: #38BDF8 !important;
        font-weight: bold;
        text-align: center;
        margin-top: 20px;
        margin-bottom: 5px;
        font-size: 14px;
        text-transform: uppercase;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. BAŞLIK
st.markdown("<h1 style='text-align: center; color: white;'>🎯 RADAR-X</h1>", unsafe_allow_html=True)

# 4. ARAMA KUTUSU
search_query = st.text_input("", placeholder="Ürün veya model yazın...", label_visibility="collapsed")

if search_query:
    q = urllib.parse.quote(search_query)

    # MAĞAZA VERİLERİ
    stores = [
        {"n": "SAHİBİNDEN", "u": f"https://www.sahibinden.com/arama?query={q}"},
        {"n": "ARABAM.COM", "u": f"https://www.arabam.com/ikinci-el?searchText={q}"},
        {"n": "TRENDYOL", "u": f"https://www.trendyol.com/sr?q={q}"},
        {"n": "AMAZON", "u": f"https://www.amazon.com.tr/s?k={q}"},
        {"n": "HEPSİBURADA", "u": f"https://www.hepsiburada.com/ara?q={q}"},
        {"n": "AKAKÇE (ANALİZ)", "u": f"https://www.akakce.com/arama/?q={q}"}
    ]

    # MOBİL İÇİN TEKLİ SÜTUN (Daha garanti tıklama sağlar)
    for s in stores:
        st.markdown(f'<div class="store-label">{s["n"]}</div>', unsafe_allow_html=True)
        # Link butonu yerine doğrudan HTML link kullanarak tıklama sorununu kökten çözelim
        st.link_button(f"👉 {s['n']} GİT", s['u'], use_container_width=True)

else:
    st.markdown("<p style='text-align:center; color:gray;'>Arama yaparak başlayın.</p>", unsafe_allow_html=True)

# 5. REHBER (MOBİL)
with st.expander("📲 Uygulama Olarak Nasıl Eklenir?"):
    st.write("iPhone: Paylaş > Ana Ekrana Ekle")
    st.write("Android: Sağ üstte 3 nokta > Ana Ekrana Ekle")