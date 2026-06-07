import streamlit as st

# ================= CONFIG =================
st.set_page_config(
    page_title="Chatbot Brosur PMB",
    page_icon="📄",
    layout="wide"
)

# ================= STYLE UI MODERN =================
st.markdown("""
<style>

html, body, [class*="css"]  {
    font-family: 'Segoe UI';
}

/* BACKGROUND */
.stApp {
    background: linear-gradient(135deg, #87CEEB, #E0F7FF);
}

/* HEADER */
.header {
    text-align: center;
    padding: 10px;
}

/* TITLE */
.title {
    font-size: 40px;
    font-weight: 900;
    color: #0b3c5d;
}

/* SUBTITLE */
.subtitle {
    font-size: 16px;
    color: #1e4e6e;
    margin-bottom: 20px;
}

/* CHAT BOX */
.chat-user {
    background: linear-gradient(135deg, #d6f0ff, #ffffff);
    padding: 12px 15px;
    border-radius: 15px;
    margin: 6px 0;
    text-align: right;
    color: #00334d;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.08);
}

.chat-bot {
    background: #ffffff;
    padding: 12px 15px;
    border-radius: 15px;
    margin: 6px 0;
    border-left: 6px solid #1e90ff;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.08);
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #dff6ff, #ffffff);
}

/* BUTTON */
.stButton > button {
    width: 100%;
    border-radius: 10px;
    border: none;
    background: #1e90ff;
    color: white;
    font-weight: 600;
    transition: 0.3s;
}

.stButton > button:hover {
    background: #0b78d1;
    transform: scale(1.02);
}

/* INPUT */
.stTextInput > div > div > input {
    border-radius: 10px;
    padding: 10px;
}

.footer {
    text-align: center;
    color: #333;
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)

# ================= DATA BROSUR =================
brosur = {
    "prodi": "Program Studi Sains Data mempelajari analisis data, machine learning, dan statistik.",
    "pendaftaran": "Pendaftaran bisa dilakukan secara online melalui sistem resmi kampus.",
    "syarat": "Syarat: Ijazah SMA/SMK, KTP, dan pas foto.",
    "biaya": "Informasi biaya dapat diperoleh melalui kontak admin atau website resmi.",
    "link_daftar": "https://kampus-anda.ac.id/pendaftaran"
}

wa_number = "6283159181392"
wa_link = f"https://wa.me/{wa_number}?text=Halo%20saya%20ingin%20bertanya%20tentang%20PMB"

# ================= SESSION =================
if "chat" not in st.session_state:
    st.session_state.chat = []

if "nama" not in st.session_state:
    st.session_state.nama = ""

# ================= HEADER =================
st.markdown("""
<div class='header'>
    <div class='title'>🎓 Chatbot PMB Sains Data</div>
    <div class='subtitle'>Universitas PGRI Sumatera Barat</div>
</div>
""", unsafe_allow_html=True)

# ================= BOT RESPONSE =================
def bot_reply(text):
    text = text.lower()

    if "halo" in text:
        return f"Halo {st.session_state.nama or 'User'} 👋 Ada yang ingin kamu tanyakan?"

    elif "sains data" in text:
        return brosur["prodi"]

    elif "syarat" in text:
        return brosur["syarat"]

    elif "biaya" in text:
        return brosur["biaya"]

    elif "daftar" in text or "cara" in text:
        return brosur["pendaftaran"]

    elif "link" in text:
        return f"""
📝 <b>Link Pendaftaran Resmi</b><br><br>
👉 <a href="{brosur['link_daftar']}" target="_blank">Klik untuk Daftar Sekarang</a>
"""

    else:
        return "Silakan pilih menu: Sains Data, Syarat, Biaya, atau Link Pendaftaran."

# ================= LAYOUT =================
left, center, right = st.columns([1, 3, 1])

# ================= SIDEBAR =================
with st.sidebar:
    st.markdown("## 🎓 Info Kampus")
    st.info("Chatbot PMB Sains Data UPGRISBA")
    st.write("Silakan gunakan menu atau ketik pertanyaan")
    st.markdown("### 📲 WhatsApp Admin")
    st.link_button("Chat WhatsApp", wa_link)

# ================= LEFT MENU =================
with left:
    st.markdown("## ⚡ Menu Cepat")

    quick = [
        "Apa itu Sains Data?",
        "Syarat Pendaftaran",
        "Cara Daftar",
        "Biaya Kuliah",
        "Link Pendaftaran",
        "Halo"
    ]

    for q in quick:
        if st.button(q):
            st.session_state.chat.append(("user", q))
            st.session_state.chat.append(("bot", bot_reply(q)))
            st.rerun()

# ================= CENTER CHAT =================
with center:
    st.markdown("## 💬 Chat Area")

    for sender, msg in st.session_state.chat:
        if sender == "user":
            st.markdown(f"<div class='chat-user'>🧑 {msg}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='chat-bot'>🤖 {msg}</div>", unsafe_allow_html=True)

    user_input = st.text_input("💬 Tulis pertanyaan kamu:")

    if user_input:
        st.session_state.chat.append(("user", user_input))
        st.session_state.chat.append(("bot", bot_reply(user_input)))
        st.rerun()

# ================= FOOTER =================
st.markdown("<div class='footer'>Chatbot Brosur PMB | Streamlit 🚀</div>", unsafe_allow_html=True)