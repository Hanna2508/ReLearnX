import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

def show():
    st.set_page_config(page_title="Halaman Fisika", layout="wide", page_icon="C:assets\\image\\RLX_Favicon.png")
    
    satuan_panjang = {
    'km': 1000,
    'hm': 100,
    'dam': 10,
    'm': 1,
    'dm': 0.1,
    'cm': 0.01,
    'mm': 0.001
    }
    
    st.markdown("""
        <h1 style='
            color: #1E90FF; 
            font-family: "Comic Sans MS"; 
            font-weight: bold;'>
            ReLearn Fisika 
        </h1>
        
        <p style='
            color: #00BFFF; 
            font-size:25px; 
            font-family: "Comic Sans MS";'>
            Yuk, pelajari lagi dasar-dasar Fisika!
        </p>
        <br>
        <p style='
            color: #FF7F50; 
            font-size:25px; 
            font-family: "Comic Sans MS";'>
            Pilih materi : 
        </p>
    """, unsafe_allow_html=True)
        
    tab1, tab2, tab3 = st.tabs(["📏 Besaran dan Satuan", "🏃‍♂️ Kinematika", "⚖️ Hukum Newton"])
        
    with tab1:
        col1, col2 = st.columns(2)
            
        with col1:
            st.markdown("""
                <h3 style='
                    color: #FF7F50; 
                    font-family: "Comic Sans MS"; 
                    font-weight: bold;'>
                    📗 Materi Besaran dan Satuan
                </h3>
                        
                <h4 style='
                    color: #1E90FF; 
                    font-family: "Comic Sans MS"; 
                    font-weight: bold;'>
                    📌 Pengertian Besaran
                </h4>
                
                <div style='
                            background-color: #fff4e5;
                            padding: 12px 18px;
                            border-left: 5px solid #FF7F50;
                            border-radius: 8px;
                            font-family: "Comic Sans MS", cursive;
                            color: #333;
                            font-size: 15px;
                            line-height: 1.6;
                            box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                            margin-bottom: 12px;
                            width: 80%;
                        '>
                            <strong>Besaran</strong> adalah segala sesuatu yang dapat diukur dan memiliki satuan.
                </div>
                
                <h4 style='
                    color: #1E90FF; 
                    font-family: "Comic Sans MS"; 
                    font-weight: bold;'>
                    Besaran Pokok dan Besaran Turunan
                </h4>
            """, unsafe_allow_html=True)
            
            sub = st.radio("Pilih :", ["Besaran Pokok", "Besaran Turunan"])

            if sub == "Besaran Pokok":
                    
                    st.markdown("""
                        <h4 style='
                            color: #1E90FF; 
                            font-family: "Comic Sans MS"; 
                            font-weight: bold;'>
                            📌 Besaran Pokok
                        </h4>
                        
                        <div style='
                            background-color: #fff4e5;
                            padding: 12px 18px;
                            border-left: 5px solid #FF7F50;
                            border-radius: 8px;
                            font-family: "Comic Sans MS", cursive;
                            color: #333;
                            font-size: 15px;
                            line-height: 1.6;
                            box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                            margin-bottom: 12px;
                            width: 80%;
                        '>
                            <strong>Besaran pokok</strong> adalah besaran dasar yang tidak diturunkan dari besaran lain dan telah ditetapkan secara internasional oleh Sistem Satuan Internasional (SI).
                        </div>
                    """, unsafe_allow_html=True)
                    st.markdown("""
                | No | Besaran Pokok       | Satuan SI     | Lambang | Alat Ukur         |
                |----|---------------------|---------------|---------|-------------------|
                | 1  | Panjang             | meter         | m       | mistar            |
                | 2  | Massa               | kilogram      | kg      | neraca            |
                | 3  | Waktu               | sekon         | s       | stopwatch         |
                | 4  | Suhu                | kelvin        | K       | termometer        |
                | 5  | Kuat Arus Listrik   | ampere        | A       | ammeter           |
                | 6  | Jumlah Zat          | mol           | mol     | -                 |
                | 7  | Intensitas Cahaya   | candela       | cd      | fotometer         |
                """, unsafe_allow_html=True)
                    
            elif sub == "Besaran Turunan":
                    st.markdown("""
                        <h4 style='
                            color: #1E90FF; 
                            font-family: "Comic Sans MS"; 
                            font-weight: bold;'>
                            📌 Besaran Turunan
                        </h4>
                        
                        <div style='
                            background-color: #fff4e5;
                            padding: 12px 18px;
                            border-left: 5px solid #FF7F50;
                            border-radius: 8px;
                            font-family: "Comic Sans MS", cursive;
                            color: #333;
                            font-size: 15px;
                            line-height: 1.6;
                            box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                            margin-bottom: 12px;
                            width: 80%;
                        '>
                            <strong>Besaran turunan</strong> berasal dari kombinasi besaran pokok. Misalnya, kecepatan diturunkan dari panjang dan waktu.
                        </div>
                    """, unsafe_allow_html=True)
                    st.markdown("""
                | No | Besaran Turunan | Satuan SI   | Rumus                                |
                |----|------------------|-------------|--------------------------------------|
                | 1  | Luas             | m²          | panjang × lebar                      |
                | 2  | Volume           | m³          | panjang × lebar × tinggi             |
                | 3  | Kecepatan        | m/s         | jarak / waktu                        |
                | 4  | Percepatan       | m/s²        | perubahan kecepatan / waktu          |
                | 5  | Gaya             | N           | massa × percepatan (F = m × a)       |
                | 6  | Tekanan          | Pa          | gaya / luas                          |
                | 7  | Energi           | J           | gaya × jarak                         |
                """, unsafe_allow_html=True)
                    
            st.markdown("""
                        <h4 style='
                            color: #1E90FF; 
                            font-family: "Comic Sans MS"; 
                            font-weight: bold;'>
                            📌 Konversi Satuan
                        </h4>
                        
                        <div style='
                            background-color: #fff4e5;
                            padding: 12px 18px;
                            border-left: 5px solid #FF7F50;
                            border-radius: 8px;
                            font-family: "Comic Sans MS", cursive;
                            color: #333;
                            font-size: 15px;
                            line-height: 1.6;
                            box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                            margin-bottom: 12px;
                            width: 80%;
                        '>
                            Gunakan tangga satuan untuk mengubah satuan panjang, massa, atau waktu. Berikut gambar tangga satuan :
                        </div>
            """, unsafe_allow_html=True)
            st.image("C:assets\\image\\Tangga_besaran.png", width=300)
            st.markdown("""
                        <div style='
                            background-color: #fff4e5;
                            padding: 12px 18px;
                            border-left: 5px solid #FF7F50;
                            border-radius: 8px;
                            font-family: "Comic Sans MS", cursive;
                            color: #333;
                            font-size: 15px;
                            line-height: 1.6;
                            box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                            margin-bottom: 12px;
                            width: 60%;
                        '>
                            Aturan:<br>
                            🔹 Turun 1 anak tangga → ×10<br>
                            🔹 Naik 1 anak tangga → ÷10
                        </div>
            """, unsafe_allow_html=True)
                    
            with col2:
                st.markdown("""
                        <h4 style='
                            color: #1E90FF; 
                            font-family: "Comic Sans MS"; 
                            font-weight: bold;'>
                            📏 Konversi Panjang
                        </h4>
                """, unsafe_allow_html=True)

                col1, col2, col3 = st.columns(3)
                with col1:
                    nilai = st.number_input("Masukkan nilai panjang:", value=0)
                with col2:
                    satuan_dari = st.selectbox("Dari satuan:", satuan_panjang.keys())
                with col3:
                    satuan_ke = st.selectbox("Ke satuan:", satuan_panjang.keys())

                hasil = nilai * satuan_panjang[satuan_dari] / satuan_panjang[satuan_ke]
                st.success(f"Hasil konversi: {hasil:.5f} {satuan_ke}")
                
               #Quiz Singkat Besaran dan Satuan
                st.markdown("""
                    <br>
                    <div style='
                        background-color: #fff4e5;
                        padding: 15px 20px;
                        border-left: 6px solid #FF7F50;
                        border-radius: 8px;
                        font-family: "Comic Sans MS", cursive;
                        color: #4a2c14;
                        font-size: 16px;
                        box-shadow: 2px 2px 8px rgba(255, 127, 80, 0.2);
                        margin-bottom: 10px;
                    '>
                        💡 Kamu bisa melakukan latihan kecil Besaran & Satuan dengan mengklik panah di bawah ini!
                    </div>
                """, unsafe_allow_html=True)

                with st.expander("Kuis Besaran dan Satuan"):
                
                    st.markdown("**1. Gaya adalah besaran ...**")
                    jawaban1a = st.radio("Pilih jawaban:", ["--Pilih salah satu--","Pokok", "Turunan"], key="a1", index=0)
                    if jawaban1a:
                        if jawaban1a == "Turunan":
                            st.success("✅ Benar! Gaya adalah besaran turunan.")
                        elif jawaban1a == "Pokok":
                            st.error("❌ Salah. Gaya merupakan besaran turunan.")
                        else:
                            st.info("Silakan pilih jawaban terlebih dahulu.")

                    st.markdown("**2. Satuan SI untuk suhu adalah ...**")
                    jawaban2a = st.radio("Pilih jawaban:", ["--Pilih salah satu--","Celsius", "Kelvin", "Fahrenheit"], key="a2", index=0)
                    if jawaban2a:
                        if jawaban2a == "Kelvin":
                            st.success("✅ Benar! Satuan SI untuk suhu adalah Kelvin.")
                        elif jawaban2a in ["Celsius", "Fahrenheit"]:
                            st.error("❌ Salah. Satuan SI untuk suhu adalah Kelvin.")
                        else:
                            st.info("Silakan pilih jawaban terlebih dahulu.")

                    st.markdown("**3. Berikut ini merupakan besaran pokok, kecuali ...**")
                    jawaban3a = st.radio("Pilih jawaban:", ["--Pilih salah satu--","Kuat Arus Listrik", "Massa", "Volume", "Intensitas Cahaya"], key="a3", index=0)
                    if jawaban3a:
                        if jawaban3a == "Volume":
                            st.success("✅ Benar! Volume merupakan besaran turunan, bukan besaran pokok.")
                        elif jawaban3a in ["Kuat Arus Listrik", "Massa", "Intensitas Cahaya"]:
                            st.error("❌ Salah. Pilihan ini merupakan besaran pokok.")
                        else:
                            st.info("Silakan pilih jawaban terlebih dahulu.")

                
        with tab2:
            col3, col4 = st.columns(2)
            
            with col3:
                st.markdown("""
                <h3 style='
                    color: #FF7F50; 
                    font-family: "Comic Sans MS"; 
                    font-weight: bold;'>
                    📗 Materi Kinematika
                </h3>
                            
                <h4 style='
                    color: #1E90FF; 
                    font-family: "Comic Sans MS"; 
                    font-weight: bold;'>
                    📌 Pengertian Kinematika
                </h4>
                
                <div style='
                    background-color: #fff4e5;
                    padding: 12px 18px;
                    border-left: 5px solid #FF7F50;
                    border-radius: 8px;
                    font-family: "Comic Sans MS", cursive;
                    color: #333;
                    font-size: 15px;
                    line-height: 1.6;
                    box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                    margin-bottom: 12px;
                    width: 80%;
                '>
                    <strong>Kinematika</strong> adalah cabang Fisika yang mempelajari gerak benda tanpa memperhatikan penyebab gerak tersebut (gaya).Fokus utama kinematika adalah deskripsi gerak, seperti posisi, kecepatan, dan percepatan terhadap waktu.
                </div>
                    
                >Contoh sehari-hari: mobil bergerak, bola jatuh, orang berjalan.
                
                <h4 style='
                    color: #1E90FF; 
                    font-family: "Comic Sans MS"; 
                    font-weight: bold;'>
                    📌 Besaran dan Satuan dalam Kinematika
                </h4>
                
                | Besaran       | Simbol | Satuan (SI) | Jenis     |
                |---------------|--------|-------------|-----------|
                | Posisi        | x      | meter (m)   | Vektor    |
                | Perpindahan   | Δx     | meter (m)   | Vektor    |
                | Jarak         | s      | meter (m)   | Skalar    |
                | Kecepatan     | v      | m/s         | Vektor    |
                | Kelajuan      |        | m/s         | Skalar    |
                | Percepatan    | a      | m/s²        | Vektor    |
                
                <h4 style='
                    color: #1E90FF; 
                    font-family: "Comic Sans MS"; 
                    font-weight: bold;'>
                    📌 Gerak Lurus Beraturan (GLB)
                </h4>
                
                <div style='
                    background-color: #fff4e5;
                    padding: 12px 18px;
                    border-left: 5px solid #FF7F50;
                    border-radius: 8px;
                    font-family: "Comic Sans MS", cursive;
                    color: #333;
                    font-size: 15px;
                    line-height: 1.6;
                    box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                    margin-bottom: 12px;
                    width: 80%;
                '>
                    <strong>GLB</strong> adalah gerak benda dalam lintasan lurus dengan kecepatan tetap. Artinya, tidak ada percepatan (a = 0), sehingga kecepatan tidak berubah sepanjang waktu.<br>Rumus:
                </div>
                """, unsafe_allow_html=True)
                
                incol7, incol8 = st.columns([2,1])
                
                with incol7:
                    st.latex(r"x=x_0+v⋅t")
                with incol8:
                    st.write("")
                    
                st.markdown("""
                    <div style='
                        background-color: #fff4e5;
                        padding: 12px 18px;
                        border-left: 5px solid #FF7F50;
                        border-radius: 8px;
                        font-family: "Comic Sans MS", cursive;
                        color: #333;
                        font-size: 15px;
                        line-height: 1.6;
                        box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                        margin-bottom: 12px;
                        width: 60%;
                    '>
                        Keterangan:<br>
                        🔹<b>x:</b> posisi akhir benda (m)<br>
                        🔹<b>x_0:</b> posisi awal benda (m)<br>
                        🔹<b>v:</b> kecepatan konstan (m/s atau km/jam)<br>
                        🔹<b>t:</b> waktu (s)             
                    </div>
                    
                    >Contoh: Sebuah mobil melaju lurus di jalan tol dengan kecepatan tetap 60 km/jam selama 2 jam. Maka jarak yang ditempuh:<br>$x=x_0+v⋅t=0+60⋅2=120 km$
                    
                    <h4 style='
                        color: #1E90FF; 
                        font-family: "Comic Sans MS"; 
                        font-weight: bold;'>
                        📌 Gerak Lurus Berubah Beraturan (GLBB)
                    </h4>
                    
                    <div style='
                        background-color: #fff4e5;
                        padding: 12px 18px;
                        border-left: 5px solid #FF7F50;
                        border-radius: 8px;
                        font-family: "Comic Sans MS", cursive;
                        color: #333;
                        font-size: 15px;
                        line-height: 1.6;
                        box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                        margin-bottom: 12px;
                        width: 80%;
                    '>
                        GLBB adalah gerak benda dalam lintasan lurus dengan percepatan tetap. Kecepatan benda berubah secara teratur, bisa bertambah (dipercepat) atau berkurang (diperlambat).
                    </div>
    
                """, unsafe_allow_html=True)
                
                st.markdown("""
                    <p style='
                        font-size:16px; 
                        color:#444; 
                        font-family: "Comic Sans MS";'>
                        Rumus:<br>1. Kecepatan saat waktu t:
                    </p>
                """, unsafe_allow_html=True)
                
                st.latex(r"v = v_0 + a \cdot t")
                st.markdown("""
                    >Rumus ini digunakan saat kita ingin tahu kecepatan setelah beberapa detik.
                    <p style='
                        font-size:16px; 
                        color:#444; 
                        font-family: "Comic Sans MS";'>
                        2. Posisi setelah waktu t:
                    </p>
                """, unsafe_allow_html=True)
                st.latex(r"x = x_0 + v_0 t + \frac{1}{2} a t^2")
                st.markdown("""
                    >Digunakan untuk mencari posisi/ jarak setelah waktu tertentu ketika ada percepatan.
                    <p style='
                        font-size:16px; 
                        color:#444; 
                        font-family: "Comic Sans MS";'>
                        3. Hubungan antara kecepatan dan posisi (tanpa waktu):
                    </p>
                """, unsafe_allow_html=True)
                st.latex(r"v^2 = v_0^2 + 2a(x - x_0)")
                st.markdown(">Dipakai kalau tidak tahu atau tidak ingin menggunakan waktu, hanya ingin tahu hubungan antara posisi dan kecepatan.")
                
                st.markdown("""
                    <div style='
                        background-color: #fff4e5;
                        padding: 12px 18px;
                        border-left: 5px solid #FF7F50;
                        border-radius: 8px;
                        font-family: "Comic Sans MS", cursive;
                        color: #333;
                        font-size: 15px;
                        line-height: 1.6;
                        box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                        margin-bottom: 12px;
                        width: 60%;
                    '>
                        Keterangan:<br>
                        🔹<b>x:</b> posisi akhir benda (m)<br>
                        🔹<b>x_0:</b> posisi awal benda (m)<br>
                        🔹<b>v:</b> kecepatan konstan (m/s atau km/jam)<br>
                        🔹<b>v_0:</b> kecepatan awal (m/s)<br>
                        🔹<b>a:</b> Percepatan (m/s²)<br>
                        🔹<b>t:</b> waktu (s)             
                    </div>
                            
                
                """, unsafe_allow_html=True)
                st.markdown(">Contoh: Sebuah benda dijatuhkan dari ketinggian dengan kecepatan awal 0 m/s dan percepatan gravitasi 10 m/s². Berapa kecepatan benda setelah 3 detik?<br>$v = v_0 + a \\cdot t =0 + 10⋅3 = 30 m/s$", unsafe_allow_html=True)
                
            with col4:
                st.markdown("""
                    <h4 style='
                        color: #1E90FF; 
                        font-family: "Comic Sans MS"; 
                        font-weight: bold;'>
                        🚗 Simulasi GLBB
                    </h4>
                """, unsafe_allow_html=True)
                x0 = st.number_input("Posisi awal (m)", value=0)
                v0 = st.number_input("Kecepatan awal (m/s)", value=0)
                a = st.number_input("Percepatan (m/s²)", value=0)
                t = st.slider("Waktu (s)", 0, 20, 10)

                # Perhitungan waktu dan posisi
                time = np.linspace(0, t, 100)
                x = x0 + v0 * time + 0.5 * a * time**2

                # Plot grafik posisi terhadap waktu
                fig, ax = plt.subplots(figsize=(6, 4))
                ax.plot(time, x, label="Posisi (x)", color= "#1E90FF")
                ax.set_xlabel("Waktu (s)")
                ax.set_ylabel("Posisi (m)")
                ax.set_title("Grafik (GLBB)")
                ax.legend()
                ax.grid(True)
                st.pyplot(fig)
                x_akhir = int(x0 + v0 * t + 0.5 * a * t**2)
                x_pindah = x_akhir - x0
                
                st.markdown(f"""
                            <h4 style='
                                color: #1E90FF; 
                                font-family: "Comic Sans MS"; 
                                font-weight: bold;'>
                                Penjelasan Grafik:
                            </h4>
                            
                            <div style='
                                background-color: #fff4e5;
                                border-left: 5px solid #FF7F50;
                                padding: 12px 18px;
                                border-radius: 6px;
                                font-family: "Comic Sans MS", cursive;
                                color: #333;
                                font-size: 16px;
                                line-height: 1.6;
                                margin-top: 10px;
                            '>
                                Benda memulai gerak dari posisi awal <b>{x0} meter</b> dengan kecepatan awal <b>{v0} m/s</b> dan percepatan <b>{a} m/s²</b>. 
                                Benda bergerak selama <b>{t} detik</b> maka posisi akhir benda adalah <b>{x_akhir} meter</b>. Artinya benda itu menempuh jarak sejauh <b>{x_pindah} meter</b>.
                            </div>
                """, unsafe_allow_html=True)
                
                # Quiz singkat kinematika
                st.markdown("""
                    <br>
                    <div style='
                        background-color: #fff4e5;
                        padding: 15px 20px;
                        border-left: 6px solid #FF7F50;
                        border-radius: 8px;
                        font-family: "Comic Sans MS", cursive;
                        color: #4a2c14;
                        font-size: 16px;
                        box-shadow: 2px 2px 8px rgba(255, 127, 80, 0.2);
                        margin-bottom: 10px;
                    '>
                        💡 Kamu bisa melakukan latihan kecil Kinematika dengan mengklik panah di bawah ini!
                    </div>
                """, unsafe_allow_html=True)
                
                with st.expander("Kuis Kinematika"):
                
                    st.markdown("**1. Gerak benda dalam lintasan lurus dengan percepatan tetap. Kecepatan benda berubah secara teratur disebut?**")
                    jawaban1b = st.radio("Pilih jawaban:", ["--Pilih salah satu--", "GLB", "GLBB", "Kinematika"], key="b1", index=0)
                    if jawaban1b:
                        if jawaban1b == "GLBB":
                            st.success("✅ Benar! Jawaban nya adalah GLBB.")
                        elif jawaban1b in ["GLB", "Kinematika"]:
                            st.error("❌ Salah. Jawaban yang benar adalah GLBB.")
                        else:
                            st.info("Silakan pilih jawaban terlebih dahulu.")

                    st.markdown("**2. Manakah yang bukan contoh kinematika?**")
                    jawaban2b = st.radio("Pilih jawaban:", ["--Pilih salah satu--", "Mobil bergerak 60 km/jam", "Bola jatuh bebas", "Orang berjalan 5 m dalam 10 detik", "Gaya mendorong benda"], key="b2", index=0)
                    if jawaban2b:
                        if jawaban2b == "Gaya mendorong benda":
                            st.success("✅ Benar! Gaya merupakan dinamika, bukan kinematika.")
                        elif jawaban2b in ["Mobil bergerak 60 km/jam", "Bola jatuh bebas", "Orang berjalan 5 m dalam 10 detik"]:
                            st.error("❌ Salah. Pilihan ini merupakan Kinematika.")
                        else:
                            st.info("Silakan pilih jawaban terlebih dahulu.")

                    st.markdown("**3. Sebuah benda mulai dari diam dan mengalami percepatan 4 m/s². Berapa kecepatannya setelah 5 detik?**")
                    jawaban3b = st.radio("Pilih jawaban:", ["--Pilih salah satu--", "20 m/s", "60 m/s", "22 m/s"], key="b3", index=0)
                    if jawaban3b:
                        if jawaban3b == "20 m/s":
                            st.success("✅ Benar! Kecepatan akhir adalah 20 m/s.")
                        elif jawaban3b in ["60 m/s", "22 m/s"]:
                            st.error("❌ Salah. Jawaban yang benar adalah 20 m/s.")
                        else:
                            st.info("Silakan pilih jawaban terlebih dahulu.")

    
        with tab3:
            col5, col6 = st.columns(2)
            
            with col5:
                st.markdown("""
                <h3 style='
                    color: #FF7F50; 
                    font-family: "Comic Sans MS"; 
                    font-weight: bold;'>
                    📗 Materi Hukum Newton
                </h3>
                            
                <h4 style='
                    color: #1E90FF; 
                    font-family: "Comic Sans MS"; 
                    font-weight: bold;'>
                    📌 Hukum Newton 
                </h4>
                
                <div style='
                        background-color: #fff4e5;
                        padding: 12px 18px;
                        border-left: 5px solid #FF7F50;
                        border-radius: 8px;
                        font-family: "Comic Sans MS", cursive;
                        color: #333;
                        font-size: 15px;
                        line-height: 1.6;
                        box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                        margin-bottom: 12px;
                        width: 80%;
                    '>
                    Hukum Newton menjelaskan hubungan antara gaya, massa, dan gerak benda. Ada tiga hukum utama, masing-masing menggambarkan prinsip dasar dalam dinamika (ilmu tentang gerak dan gaya).
                    </div>
               
                <h4 style='
                    color: #1E90FF; 
                    font-family: "Comic Sans MS"; 
                    font-weight: bold;'>
                    📌 Hukum Newton I (Hukum Kelembaman)
                </h4>
                
                <div style='
                        background-color: #fff4e5;
                        padding: 12px 18px;
                        border-left: 5px solid #FF7F50;
                        border-radius: 8px;
                        font-family: "Comic Sans MS", cursive;
                        color: #333;
                        font-size: 15px;
                        line-height: 1.6;
                        box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                        margin-bottom: 12px;
                        width: 80%;
                    '>
                    "Sebuah benda akan tetap diam atau bergerak lurus beraturan jika tidak ada gaya total yang bekerja padanya."<br>Rumus :               
                    </div>
            
                """, unsafe_allow_html=True)
                
                incol5, incol6 = st.columns([4,1])
                
                with incol5:
                    st.latex(r"""
                    \sum F = 0 \Rightarrow v = \text{konstan}
                    """)
                with incol6:
                    st.write("")
                    
                st.markdown(""" 
                    <div style='
                        background-color: #fff4e5;
                        padding: 12px 18px;
                        border-left: 5px solid #FF7F50;
                        border-radius: 8px;
                        font-family: "Comic Sans MS", cursive;
                        color: #333;
                        font-size: 15px;
                        line-height: 1.6;
                        box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                        margin-bottom: 12px;
                        width: 80%;
                    '>
                        Makna : Benda cenderung mempertahankan keadaan geraknya. Tanpa gaya total (resultan gaya), tidak ada percepatan.
                    </div>           
                    
                    >Contoh:<br>
                    🔹Koin tetap diam di atas meja sampai disentuh.<br>
                    🔹Mobil yang melaju lurus dengan kecepatan tetap jika tidak ada gaya luar seperti gesekan.
                """, unsafe_allow_html=True)
                
                st.markdown("""
                <h4 style='
                    color: #1E90FF; 
                    font-family: "Comic Sans MS"; 
                    font-weight: bold;'>
                    📌 Hukum Newton II (Hukum Percepatan) 
                </h4>
                
                 <div style='
                        background-color: #fff4e5;
                        padding: 12px 18px;
                        border-left: 5px solid #FF7F50;
                        border-radius: 8px;
                        font-family: "Comic Sans MS", cursive;
                        color: #333;
                        font-size: 15px;
                        line-height: 1.6;
                        box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                        margin-bottom: 12px;
                        width: 80%;
                '>
                "Percepatan sebuah benda sebanding dengan gaya total yang bekerja padanya dan berbanding terbalik dengan massanya."<br>Rumus :               
                </div>
                
                """, unsafe_allow_html=True)
                
                incol3, incol4 = st.columns([4,1])
                
                with incol3:
                    st.latex(r"""
                    \sum F = m \cdot a
                    """)
                with incol4:
                    st.write("")
                    
                st.markdown("""
                    <div style='
                        background-color: #fff4e5;
                        padding: 12px 18px;
                        border-left: 5px solid #FF7F50;
                        border-radius: 8px;
                        font-family: "Comic Sans MS", cursive;
                        color: #333;
                        font-size: 15px;
                        line-height: 1.6;
                        box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                        margin-bottom: 12px;
                        width: 80%;
                    '>
                        Keterangan:<br><b>∑F:</b> resultan gaya (N)<br><b>m:</b> Massa (kg)<br><b>a:</b> Percepatan (m/s²)<br><br>
                        Makna : Gaya menyebabkan perubahan gerak (percepatan). Semakin besar massa, semakin sulit mengubah geraknya.
                    </div>  
                    
                    >Contoh:<br>
                    🔹Mendorong keranjang belanja ringan vs. berat.<br>
                    🔹Semakin besar dorongan (gaya), semakin cepat benda bergerak.
                """, unsafe_allow_html=True)
                
                st.markdown("""
                <h4 style='
                    color: #1E90FF; 
                    font-family: "Comic Sans MS"; 
                    font-weight: bold;'>
                    📌 Hukum Newton III (Aksi–Reaksi)
                </h4>
                
                <div style='
                        background-color: #fff4e5;
                        padding: 12px 18px;
                        border-left: 5px solid #FF7F50;
                        border-radius: 8px;
                        font-family: "Comic Sans MS", cursive;
                        color: #333;
                        font-size: 15px;
                        line-height: 1.6;
                        box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                        margin-bottom: 12px;
                        width: 80%;
                '>
                "Setiap aksi selalu menimbulkan reaksi yang sama besar dan berlawanan arah."<br> Rumus :             
                </div>
                
                """, unsafe_allow_html=True)
                
                incol1, incol2 = st.columns([4,1])
                
                with incol1:
                    st.latex(r"""
                    F_{aksi} = -F_{reaksi}
                    """)
                with incol2:
                    st.write("")
                    
                st.markdown("""   
                    <div style='
                        background-color: #fff4e5;
                        padding: 12px 18px;
                        border-left: 5px solid #FF7F50;
                        border-radius: 8px;
                        font-family: "Comic Sans MS", cursive;
                        color: #333;
                        font-size: 15px;
                        line-height: 1.6;
                        box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                        margin-bottom: 12px;
                        width: 80%;
                    '>
                        Makna : Gaya selalu muncul berpasangan. Tidak pernah ada gaya tunggal, aksi dan reaksi selalu bekerja pada benda yang berbeda.

                    </div> 
                       
                    >Contoh:<br>
                    🔹Ketika kamu menekan meja, meja menekan tanganmu balik.<br>
                    🔹Roket meluncur ke atas karena gas terdorong ke bawah.
                """, unsafe_allow_html=True)
                
            with col6:
                # Grafik interaktif Gaya vs Percepatan
                st.markdown("""
                <h4 style='
                    color: #1E90FF; 
                    font-family: "Comic Sans MS"; 
                    font-weight: bold;'>
                    📈 Grafik Gaya vs Percepatan
                </h4>
                
                <p style='
                    font-size:16px; 
                    color:#444; 
                    font-family: "Comic Sans MS";'>
                    Pilih massa tetap untuk grafik (kg)
                </p> 
                """, unsafe_allow_html=True)
                massa_grafik = st.slider("Pilih massa (kg)", 1, 30, 5)

                # Buat data gaya dan percepatan
                gaya_array = np.linspace(0, 50, 100)
                a_array = gaya_array / massa_grafik

                fig2, ax = plt.subplots(figsize=(6, 4))
                ax.plot(gaya_array, a_array, color='#1E90FF')
                ax.set_xlabel("Gaya (N)")
                ax.set_ylabel("Percepatan (m/s²)")
                ax.set_title(f"Hubungan Gaya dan Percepatan (massa = {massa_grafik} kg)")
                ax.grid(True)
                st.pyplot(fig2)
                st.markdown("""
                <hr style='border:1px solid #ccc;'>

                <h5 style='
                    color: #1E90FF; 
                    font-family: "Comic Sans MS"; 
                    font-weight: bold; 
                    margin-top:20px;'>
                    Penjelasan grafik
                </h5>
                
                <div style='
                        background-color: #fff4e5;
                        padding: 12px 18px;
                        border-left: 5px solid #FF7F50;
                        border-radius: 8px;
                        font-family: "Comic Sans MS", cursive;
                        color: #333;
                        font-size: 15px;
                        line-height: 1.6;
                        box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                        margin-bottom: 12px;
                        width: 100%;
                    '>
                    Grafik di atas menunjukkan bahwa percepatan benda meningkat secara linier seiring bertambahnya gaya. 
                    Namun, untuk massa yang lebih besar, percepatan menjadi lebih kecil pada gaya yang sama. 
                    Hal ini sesuai dengan Hukum Newton II:
                    <br><br>
                    <b>F = m × a → a = F / m</b><br>
                    Artinya, semakin besar massa, semakin kecil percepatan jika gaya tidak berubah.
                </div> 

                """, unsafe_allow_html=True)
                
                st.markdown("""
                    <br>
                    <div style='
                        background-color: #fff4e5;
                        padding: 15px 20px;
                        border-left: 6px solid #FF7F50;
                        border-radius: 8px;
                        font-family: "Comic Sans MS", cursive;
                        color: #4a2c14;
                        font-size: 15px;
                        box-shadow: 2px 2px 8px rgba(255, 127, 80, 0.2);
                        margin-bottom: 10px;
                    '>
                        💡 Kamu bisa melakukan latihan kecil Hukum Newton dengan mengklik panah di bawah ini!
                    </div>
                """, unsafe_allow_html=True)
                
                with st.expander("Kuis Hukum Newton"):
                    # Soal 1
                    st.markdown("**1. Sebuah benda diam akan tetap diam, kecuali ada gaya luar yang bekerja padanya. Pernyataan ini sesuai dengan?**")

                    jawaban1c = st.radio("Pilih jawaban:", 
                        ["--Pilih salah satu--", "Hukum Newton I", "Hukum Newton II", "Hukum Newton III"], key="c1", index=0)

                    if jawaban1c:
                        if jawaban1c == "Hukum Newton I":
                            st.success("✅ Benar! Ini adalah prinsip kelembaman pada Hukum Newton I.")
                        elif jawaban1c in ["Hukum Newton II", "Hukum Newton III"]:
                            st.error("❌ Salah. Ini adalah Hukum Newton I tentang kelembaman.")
                        else:
                            st.info("Silakan pilih jawaban terlebih dahulu.")

                    # Soal 2
                    st.markdown("**2. Gaya total pada sebuah benda adalah 18 N, dan massanya 3 kg. Berapa percepatan benda tersebut?**")

                    jawaban2c = st.radio("Pilih jawaban:", 
                        ["--Pilih salah satu--", "6 m/s²", "15 m/s²", "21 m/s²"], key="c2", index=0)

                    if jawaban2c:
                        if jawaban2c == "6 m/s²":
                            st.success("✅ Benar! a = F/m = 18/3 = 6 m/s².")
                        elif jawaban2c in ["15 m/s²", "21 m/s²"]:
                            st.error("❌ Salah. Jawabannya adalah 6 m/s².")
                        else:
                            st.info("Silakan pilih jawaban terlebih dahulu.")

                    # Soal 3
                    st.markdown("**3. Roket meluncur ke atas karena gas didorong ke bawah. Ini adalah contoh dari?**")

                    jawaban3c = st.radio("Pilih jawaban:", 
                        ["--Pilih salah satu--", "Hukum Newton I", "Hukum Newton II", "Hukum Newton III"], key="c3", index=0)

                    if jawaban3c:
                        if jawaban3c == "Hukum Newton III":
                            st.success("✅ Benar! Ini adalah contoh aksi–reaksi pada Hukum Newton III.")
                        elif jawaban3c in ["Hukum Newton I", "Hukum Newton II"]:
                            st.error("❌ Salah. Jawaban yang benar adalah Hukum Newton III.")
                        else:
                            st.info("Silakan pilih jawaban terlebih dahulu.")

        
    st.markdown("<br>", unsafe_allow_html=True)    
    if st.button("🏠 Beranda"):
        st.session_state['halaman'] = "Beranda"