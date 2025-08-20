import streamlit as st

def show():
    st.set_page_config(page_title="Beranda", layout="wide", page_icon="C:assets\\image\\RLX_Favicon.png")

    #Tempat banner ReLearnX
    st.image("C:assets\\image\\ReLearnX_banner.png", use_container_width=True)

    col1, col2 = st.columns([3,2])
    with col1:   
        st.markdown("""
        <br>
        <h2 style='
            color: #1E90FF; 
            font-family: "Comic Sans MS"; 
            font-weight: bold;'>
            Selamat Datang di ReLearnX!
        </h2>
        
        <p style='
            color: #00BFFF; 
            font-size:18px; 
            font-family: "Comic Sans MS";'>
            Tempat Seru dan Interaktif untuk Belajar Matematika dan Fisika Dasar
        </p>
        <p style='
            font-size:16px; 
            color:#444; 
            font-family: "Comic Sans MS";'>
                RelearnX merupakan aplikasi edukatif berbasis web yang menyediakan sarana belajar interaktif untuk Matematika dan Fisika dasar.<br><br>
                Aplikasi ini dirancang khusus untuk:<br>
                🔹 Mahasiswa yang membutuhkan pengulangan materi pelajaran dari jenjang SMA.<br>
                🔹 Siswa SMA yang ingin meningkatkan pemahaman dan persiapan menghadapi ujian.<br><br>
                RelearnX menyediakan:<br>
                📌 Materi ringkas dan sistematis<br>
                📌 Fitur interaktif untuk setiap materi<br>
                📌 Latihan soal dengan pembahasan langsung
        </p>
        """, unsafe_allow_html=True)

        
    with col2:
        st.markdown("<br><br><br>", unsafe_allow_html=True)
        st.image("C:assets\\image\\home_gambar.jpg", use_container_width=True)
        #<a href="https://id.lovepik.com/images/illustration-1037464.html">Knowledge  by Lovepik.com</a>
       
    st.markdown("""
        <br><br>
        <h4 style='
            color: #1E90FF; 
            font-family: "Comic Sans MS"; 
            font-weight: bold;'>
            Yuk Belajar Lagi!
        </h4>
    """, unsafe_allow_html=True)
    
    col3, col4 = st.columns(2)
    
    with col3: 
        st.markdown("""
        <p style='
            font-size:16px; 
            color:#444; 
            font-family: "Comic Sans MS";'>
            Belajar dasar Fisika seperti Besaran dan Satuan, Kinematika, dan Hukum Newton.
        </p>
        <br>
        """, unsafe_allow_html=True)
        
        col5, col6 = st.columns([2,2])
        
        with col5:
            st.image("C:assets\\image\\physics_gambar.png", use_container_width=True)
        with col6:
            st.markdown("<br><br><br><br>", unsafe_allow_html=True)
            if st.button("🔬 Masuk ke Fisika", key="btn_fisika"):
                st.session_state['halaman'] = "Fisika"
            
    with col4:
        st.markdown("""
        <p style='
            font-size:16px; 
            color:#444; 
            font-family: "Comic Sans MS";'>
            Belajar dasar Matematika seperti Aritmetika dan Aljabar Dasar, Turunan Fungsi, dan Integral Sederhana.
        <br>
        """, unsafe_allow_html=True)
        
        col5, col6 = st.columns([2,2])
        
        with col5:
            st.image("C:assets\\image\\math_gambar.png", use_container_width=True)
        with col6:
            st.markdown("<br><br><br><br>", unsafe_allow_html=True)
            if st.button("📐 Masuk ke Matematika"):
                st.session_state['halaman'] = "Matematika"