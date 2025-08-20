import streamlit as st 

from modul import home, fisika, matematika 

st.markdown("""
<style>
    /* Ganti font semua tombol Streamlit */
    .stButton > button {
        font-family: 'Comic Sans MS', cursive !important;
        font-size: 16px !important;
        font-weight: bold !important;
        background-color: #1E90FF !important; 
        color: white !important;
        border-radius: 8px !important;
        padding: 6px 20px !important;
        border: none !important;
        transition: background-color 0.3s ease;
    }

    .stButton > button:hover {
        background-color: #FF7F50 !important; 
    }
    </style>
""", unsafe_allow_html=True)
    
if 'halaman' not in st.session_state:
    st.session_state['halaman'] = "Beranda"

# Tampilkan halaman sesuai pilihan
if st.session_state['halaman'] == "Beranda":
    home.show()
elif st.session_state['halaman'] == "Fisika":
    fisika.show()
elif st.session_state['halaman'] == "Matematika":
    matematika.show()