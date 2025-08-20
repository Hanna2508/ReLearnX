import streamlit as st
import sympy as sp

def show():
    st.set_page_config(page_title="Halaman Matematika", layout="wide", page_icon="C:assets\\image\\RLX_Favicon.png")
    
    #Opening halaman ReLearn Math
    st.markdown("""
        <h1 style='
            color: #1E90FF; 
            font-family: "Comic Sans MS"; 
            font-weight: bold;'>
            ReLearn Matematika 
        </h1>
        
        <p style='
            color: #00BFFF; 
            font-size:25px; 
            font-family: "Comic Sans MS";'>
            Yuk, pelajari lagi dasar-dasar Matematika!
        </p>
        <br>
     """, unsafe_allow_html=True)
    
    # Pemilihan materi
    st.markdown("""
        <p style='
            color: #FF7F50; 
            font-size:25px; 
            font-family: "Comic Sans MS";'>
            Pilih materi : 
        </p>
    """, unsafe_allow_html=True)
    
    tab1, tab2, tab3= st.tabs(["🧮 Aritmetika dan Aljabar Dasar", "⬇️ Turunan Fungsi", "🧩 Integral Sederhana"])
    
    # tab materi Aritmetika dan Aljabar Dasar
    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            # Materi Aritmatika
            st.markdown("""
                    <h3 style='
                        color: #FF7F50; 
                        font-family: "Comic Sans MS"; 
                        font-weight: bold;'>
                        📘 Materi Aritmetika Dasar
                    </h3>
                        
                    <h4 style='
                        color: #1E90FF; 
                        font-family: "Comic Sans MS"; 
                        font-weight: bold;'>
                        📌 Operasi Hitung Bilangan Dasar
                    </h4>
            """, unsafe_allow_html=True)
            
            st.markdown("""
                <div style='
                    background-color: #f4faff;
                    padding: 20px;
                    border-left: 6px solid #1E90FF;
                    border-radius: 10px;
                    font-family: "Comic Sans MS", cursive;
                    color: #333;
                    font-size: 16px;
                    line-height: 1.7;
                    box-shadow: 1px 1px 8px rgba(0,0,0,0.05);
                    margin-bottom: 20px;
                    width: 80%;
                '>
                    <strong>🔢 Operasi Dasar Aritmetika:</strong><br><br>
                    1. Penjumlahan  
                    <span style='margin-left: 20px;'>a + b</span><br><br>
                    2. Pengurangan  
                    <span style='margin-left: 20px;'>a - b</span><br><br>
                    3. Perkalian  
                    <span style='margin-left: 20px;'>a × b</span><br><br>
                    4. Pembagian  
                    <span style='margin-left: 20px;'>a / b atau a ÷ b</span><br><br>
                    5. Pangkat (Eksponen)  
                    <span style='margin-left: 20px;'>aⁿ</span>
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
                    <h4 style='
                        color: #1E90FF; 
                        font-family: "Comic Sans MS"; 
                        font-weight: bold;'>
                        📌 Urutan Operasi Hitung
                    </h4>
            """, unsafe_allow_html=True)
            
            st.markdown("""
                <div style='
                    background-color: #f4faff;
                    padding: 20px;
                    border-left: 6px solid #1E90FF;
                    border-radius: 10px;
                    font-family: "Comic Sans MS", cursive;
                    color: #333;
                    font-size: 16px;
                    line-height: 1.7;
                    box-shadow: 1px 1px 8px rgba(0,0,0,0.05);
                    margin-bottom: 20px;
                    width: 80%;
                '>
                    <strong>🔢 Aturan PEMDAS / KPPTK :</strong><br><br>
                    <strong>KPPTK = Kurung → Pangkat → Kali/Bagi → Tambah/Kurang</strong><br><br>
                    1. Parentheses (Kurung)<br>
                    2. Exponents (Pangkat)<br>
                    3. Multiplication (Perkalian)<br>
                    4. Division (Pembagian)<br>
                    5. Addition (Penjumlahan)<br>
                    6. Subtraction (Pengurangan)
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
                    <p style='
                        font-size:16px; 
                        color:#444; 
                        font-family: "Comic Sans MS";'>
                        Contoh:
                    </p>
            """, unsafe_allow_html=True)
            
            st.write("1.")
            st.latex(r"""
            \begin{aligned}
            3 + 4 \times 2 &= 3 + 8 \\
                        &= 11
            \end{aligned}
            """)
            st.write("2.")
            st.latex(r"""
            \begin{aligned}
            (12 + 6) \div 3 &= 18 \div 3 \\
                            &= 6
            \end{aligned}
            """)
            st.write("3.")
            st.latex(r"""
            \begin{aligned}
            2^3 - 4 &= 8 - 4 \\
                    &= 4
            \end{aligned}
            """)
            
            st.markdown("""
                <h4 style='
                        color: #1E90FF; 
                        font-family: "Comic Sans MS"; 
                        font-weight: bold;'>
                        📌 Faktor dan Kelipatan
                </h4>
                        
                <div style='
                    background-color: #f4faff;
                    padding: 20px;
                    border-left: 6px solid #1E90FF;
                    border-radius: 10px;
                    font-family: "Comic Sans MS", cursive;
                    color: #333;
                    font-size: 16px;
                    line-height: 1.7;
                    box-shadow: 1px 1px 8px rgba(0,0,0,0.05);
                    margin-bottom: 20px;
                    width: 80%;
                '>
                    <strong>Faktor</strong> dari suatu bilangan adalah angka-angka yang dapat membagi habis bilangan tersebut.
                </div>
                
                > Faktor dari 12: 1, 2, 3, 4, 6, 12
                
                <div style='
                    background-color: #f4faff;
                    padding: 20px;
                    border-left: 6px solid #1E90FF;
                    border-radius: 10px;
                    font-family: "Comic Sans MS", cursive;
                    color: #333;
                    font-size: 16px;
                    line-height: 1.7;
                    box-shadow: 1px 1px 8px rgba(0,0,0,0.05);
                    margin-bottom: 20px;
                    width: 80%;
                '>
                    <strong>Kelipatan</strong> dari suatu bilangan adalah hasil perkalian bilangan tersebut dengan bilangan bulat positif.
                </div>
                
                > Kelipatan dari 4: 4, 8, 12, 16, ...
            """, unsafe_allow_html=True)
            
             # Pembatas            
            st.markdown("""
                <hr style='border: 3px solid #FF7F50; border-radius: 5px;'/>
            """, unsafe_allow_html=True)
            
            #Materi Aljabar
            st.markdown("""
                    <h3 style='
                        color: #FF7F50; 
                        font-family: "Comic Sans MS"; 
                        font-weight: bold;'>
                        📘 Materi Aljabar Dasar
                    </h3>
            """, unsafe_allow_html=True)
            st.markdown("""
                    <h4 style='
                        color: #1E90FF; 
                        font-family: "Comic Sans MS"; 
                        font-weight: bold;'>
                        📌 Variabel dan Konstanta
                    </h4>
                        
                    <p style='
                        font-size:16px; 
                        color:#444; 
                        font-family: "Comic Sans MS";'>
                        Contoh:
                    </p>
            """, unsafe_allow_html=True)
            st.latex(r"2x+3")
            st.markdown("""
                <div style='
                    background-color: #f4faff;
                    padding: 20px;
                    border-left: 6px solid #1E90FF;
                    border-radius: 10px;
                    font-family: "Comic Sans MS", cursive;
                    color: #333;
                    font-size: 16px;
                    line-height: 1.7;
                    box-shadow: 1px 1px 8px rgba(0,0,0,0.05);
                    margin-bottom: 20px;
                    width: 80%;
                '>
                    <strong>Di sini:</strong><br>
                    🔹 x adalah variabel<br>
                    🔹 2 adalah koefisien dari variabel 𝑥<br>
                    🔹 3 adalah konstanta
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
                    <h4 style='
                        color: #1E90FF; 
                        font-family: "Comic Sans MS"; 
                        font-weight: bold;'>
                        📌 Operasi Aljabar
                    </h4>
                        
                    <p style='
                        font-size:16px; 
                        color:#444; 
                        font-family: "Comic Sans MS";'>
                        Penjumlahan dan Pengurangan suku sejenis:
                    </p>
            """, unsafe_allow_html=True)
            st.latex(r"3x+2x=5x")
            st.latex(r"7x-5x=2x")
            st.markdown("""            
                    <p style='
                        font-size:16px; 
                        color:#444; 
                        font-family: "Comic Sans MS";'>
                        Perkalian:
                    </p>
            """, unsafe_allow_html=True)
            st.latex(r"""
            \begin{aligned}
            (x+2)(x−3)&=(x\times x)+(x\times-3)+(2\times x)+(2\times-3) \\
                      &=x^2−3x+2x−6 \\
                      &=x^2−x−6 
            \end{aligned}
            """)
            st.markdown("""            
                    <p style='
                        font-size:16px; 
                        color:#444; 
                        font-family: "Comic Sans MS";'>
                        Pembagian sederhana:
                    </p>
            """, unsafe_allow_html=True)
            st.latex(r"\frac{6x}{3} = 2x")
            st.markdown("""
                    <h4 style='
                        color: #1E90FF; 
                        font-family: "Comic Sans MS"; 
                        font-weight: bold;'>
                        📌 Penyelesaian Persamaan Linear
                    </h4>
            """, unsafe_allow_html=True)
            st.latex(r"""
            \begin{aligned}
            2x + 3 &= 7 \\
                2x &= 4 \\
                 x &= 2
            \end{aligned}
            """)
        with col2:
            st.markdown("""                
                    <h4 style='
                        color: #1E90FF; 
                        font-family: "Comic Sans MS"; 
                        font-weight: bold;'>
                        🧮 Kalkulator Aritmatika
                    </h4>
                    
                    <div style='
                        background-color: #f4faff;
                        padding: 12px 18px;
                        border-left: 5px solid #1E90FF;
                        border-radius: 8px;
                        font-family: "Comic Sans MS", cursive;
                        color: #333;
                        font-size: 15px;
                        line-height: 1.6;
                        box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                        margin-bottom: 12px;
                        width: 60%;
                    '>
                        <strong>Simbol-simbol Aritmetika:</strong><br>
                        🔹 <code>+</code> Penjumlahan<br>
                        🔹 <code>-</code> Pengurangan<br>
                        🔹 <code>*</code> Perkalian<br>
                        🔹 <code>/</code> Pembagian<br>
                        🔹 <code>^</code> atau <code>**</code> Perpangkatan
                    </div>
                    
                    <p style='
                        font-size:16px; 
                        color:#444; 
                        font-family: "Comic Sans MS";'>
                        Masukkan ekspresi 
                    </p>
            """, unsafe_allow_html=True)
        
            # Fitur interaktif aritmatika
            exp = st.text_input("(contoh: 3 + (4 * 2) - 5)", value="0")
            if st.button("Hitung", key="hitung"):
                    try:
                        hasil = sp.sympify(exp)
                        desimal = float(hasil.evalf())
                        st.write("Hasil : ")
                        st.latex(fr"{sp.latex(hasil)} = {desimal:.3f}")
                    except:
                        st.error("Ekspresi tidak valid. Pastikan menggunakan simbol yang benar.")
        
            if st.button("Clear", key="clr"):
                exp = ""
                
            st.markdown("""
                <br>
                <div style='
                    background-color: #e6f0fa;
                    padding: 15px 20px;
                    border-left: 6px solid #1E90FF;
                    border-radius: 8px;
                    font-family: "Comic Sans MS", cursive;
                    color: #1E2A38;
                    font-size: 16px;
                    box-shadow: 2px 2px 8px rgba(30, 144, 255, 0.2);
                    margin-bottom: 10px;
                '>
                    💡 Kamu bisa melakukan latihan kecil Aritmatika dengan mengklik panah di bawah ini!
                </div>
            """, unsafe_allow_html=True)

            # Kuis Aritmatika
            with st.expander("🧠 Kuis Aritmetika"):

                # Soal 1 - Operasi Campuran
                st.markdown("**1. Hasil dari 6 + 3 x 2 adalah ...**")
                soal1 = st.radio("Pilih jawaban:", ["--Pilih salah satu--", "12", "18", "9"], key="arit1")

                if soal1:
                    if soal1 == "12":
                        st.success("✅ Benar! 3 × 2 = 6, lalu 6 + 6 = 12.")
                    elif soal1 in ["18", "9"]:
                        st.error("❌ Salah. Ikuti urutan operasi: kali dulu baru tambah.")
                    else:
                        st.info("Silakan pilih jawaban terlebih dahulu.")

                # Soal 2 - Pecahan
                st.markdown("**2. Pecahan ½ + ¼ hasilnya adalah ...**")
                soal2 = st.radio("Pilih jawaban:", ["--Pilih salah satu--", "¾", "⅔", "⅙"], key="arit2")

                if soal2:
                    if soal2 == "¾":
                        st.success("✅ Betul! 1/2 = 2/4 → 2/4 + 1/4 = 3/4.")
                    elif soal2 in ["⅔", "⅙"]:
                        st.error("❌ Salah. Samakan penyebut dulu sebelum menjumlahkan.")
                    else:
                        st.info("Silakan pilih jawaban terlebih dahulu.")
             
            # Pembatas            
            st.markdown("""
                <hr style='border: 3px solid #FF7F50; border-radius: 5px;'/>
            """, unsafe_allow_html=True)
            
            # Fitur interaktif aljabar
            st.markdown("""
                    <h4 style='
                        color: #1E90FF; 
                        font-family: "Comic Sans MS"; 
                        font-weight: bold;'>
                        🧮 Evaluasi Ekspresi Aljabar
                    </h4>
            """, unsafe_allow_html=True)             
            fungsi_input = st.text_input("Masukkan fungsi f(x) (Contoh 3*x^2 - 5*x + 8)", value="0")
            if fungsi_input:
                    try:
                        x = sp.Symbol('x')
                        ekspresi = sp.sympify(fungsi_input)

                        st.latex(fr"f(x) = {sp.latex(ekspresi)}")

                        x_val = st.number_input("Masukkan nilai x:", value=1)

                        if st.button("Hitung"):
                            hasil = ekspresi.subs(x, x_val)
                            st.write("Hasil : ")
                            st.latex(fr"f({x_val}) = {hasil.evalf():.3f}")

                    except Exception as e:
                        st.error("❌ Ekspresi kurang benar. Gunakan format seperti contoh: 3*x**2 + 2*x - 5")
            if st.button("Clear", key="clr2"):
                fungsi_input = ""
                
            st.markdown("""
                <br>        
                <div style='
                    background-color: #e6f0fa;
                    padding: 15px 20px;
                    border-left: 6px solid #1E90FF;
                    border-radius: 8px;
                    font-family: "Comic Sans MS", cursive;
                    color: #1E2A38;
                    font-size: 16px;
                    box-shadow: 2px 2px 8px rgba(30, 144, 255, 0.2);
                    margin-bottom: 10px;
                '>
                    💡 Kamu bisa melakukan latihan kecil Aljabar dengan mengklik panah di bawah ini!
                </div>
            """, unsafe_allow_html=True)
            
            #Kuis Aljabar    
            with st.expander("🧠 Kuis Aljabar"):
                
                #Soal 1 Aljabar
                st.markdown("**3. Jika 2x + 4 = 10, maka nilai x adalah ...**")
                soal3 = st.radio("Pilih jawaban", ["--Pilih salah satu--","2", "3", "4"], key="alj1")
                if soal3:
                    if soal3 == "3":
                        st.success("✅ Benar! 2x = 6 → x = 3.")
                    elif soal3 in ["2","4"]:
                        st.error("❌ Salah. Kurangkan dulu 4 dari 10, lalu bagi 2.")
                    else:
                        st.info("Silakan pilih jawaban terlebih dahulu.")

                #Soal 2 Aljabar
                st.markdown("**4. Hasil penyederhanaan dari 3x + 5 - x + 2 adalah ...**")
                soal4 = st.radio("Pilih jawaban", ["--Pilih salah satu--","2x + 7", "4x + 7", "2x + 3"], key="alj2")
                if soal4:
                    if soal4 == "2x + 7":
                        st.success("✅ Betul! 3x - x = 2x dan 5 + 2 = 7.")
                    elif soal4 in ["4x + 7", "2x + 3"]:
                        st.error("❌ Salah. Gabungkan suku sejenis dengan benar.")
                    else:
                        st.info("Silakan pilih jawaban terlebih dahulu.")

                #Soal 3 Aljabar
                st.markdown("**5. Jika x = 4, maka nilai dari 5x - 3 adalah ...**")
                soal5 = st.radio("Pilih jawaban", ["--Pilih salah satu--","17", "20", "23"], key="alj3")
                if soal5:
                    if soal5 == "17":
                        st.success("✅ Tepat! 5×4 - 3 = 20 - 3 = 17.")
                    elif soal5 in [ "20", "23"]:
                        st.error("❌ Salah. Hitung dulu 5 dikali 4, lalu kurangkan 3.")
                    else:
                        st.info("Silakan pilih jawaban terlebih dahulu.")
                        
    with tab2:
        col3, col4 = st.columns(2)
        
        with col3:
            # Materi Turunan
            st.markdown(""" 
                        <h3 style='
                            color: #FF7F50; 
                            font-family: "Comic Sans MS"; 
                            font-weight: bold;'>
                            📘 Turunan Fungsi
                        </h3>
                """, unsafe_allow_html=True)
            
            st.markdown("""
                        <h4 style='
                            color: #1E90FF; 
                            font-family: "Comic Sans MS"; 
                            font-weight: bold;'>
                            📌 Pengertian Turunan
                        </h4>
                            
                        <div style='
                            background-color: #f4faff;
                            padding: 12px 18px;
                            border-left: 5px solid #1E90FF;
                            border-radius: 8px;
                            font-family: "Comic Sans MS", cursive;
                            color: #333;
                            font-size: 15px;
                            line-height: 1.6;
                            box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                            margin-bottom: 12px;
                            width: 80%;
                        '>
                            <strong>Turunan</strong> (dalam bahasa Inggris: derivative) adalah konsep dalam kalkulus yang menggambarkan laju perubahan suatu fungsi terhadap variabelnya.
                        </div>
                        
                        <br>
                """, unsafe_allow_html=True)
            
            st.markdown("""
                        <h4 style='
                            color: #1E90FF; 
                            font-family: "Comic Sans MS"; 
                            font-weight: bold;'>
                            📌 Aplikasi Nyata Turunan
                        </h4>
                            
                        <div style='
                            background-color: #f4faff;
                            padding: 12px 18px;
                            border-left: 5px solid #1E90FF;
                            border-radius: 8px;
                            font-family: "Comic Sans MS", cursive;
                            color: #333;
                            font-size: 15px;
                            line-height: 1.6;
                            box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                            margin-bottom: 12px;
                            width: 80%;
                        '>
                        <b>1. Menentukan Kecepatan (Turunan dari Posisi terhadap Waktu)</b><br>
                        Misalnya kamu sedang mengendarai mobil dan posisi mobil terhadap waktu direkam, kamu bisa menggunakan turunan untuk:<br>
                        🔹 Mengetahui seberapa cepat mobilmu pada waktu tertentu<br>
                        🔹 Mengetahui kapan mobilmu berhenti (ketika kecepatan = 0)
                        <br><br>
                        
                        <b>2. Menentukan Laju Pertumbuhan Populasi</b><br>
                        🔹 Menentukan kapan populasi tumbuh paling cepat (misalnya pertumbuhan penduduk, bakteri, dll)<br>
                        🔹 Mengetahui apakah pertumbuhan melambat atau meningkat seiring waktu
                        </div>
                        
                        <br>
                """, unsafe_allow_html=True)
            
            st.markdown("""
                        <h4 style='
                            color: #1E90FF; 
                            font-family: "Comic Sans MS"; 
                            font-weight: bold;'>
                            📌 Notasi Turunan
                        </h4>
                        
                        <p style='
                            font-size:16px; 
                            color:#444; 
                            font-family: "Comic Sans MS";'>
                            Turunan dari fungsi 𝑓(𝑥) terhadap 𝑥 dapat ditulis dalam berbagai bentuk:
                        </p>
                """, unsafe_allow_html=True)
            labels = ["Ⅰ", "ⅠⅠ", "ⅠⅠⅠ", "Ⅳ"]
            expressions = [
                r"f'(x)",
                r"\frac{dy}{dx}",
                r"\frac{df(x)}{dx}",
                r"D_x f(x)"
            ]

            bg_colors = ["#1E90FF", "#FF7F50", "#1E90FF", "#FF7F50"]  

            for i in range(len(labels)):
                incol1, incol2, incol3 = st.columns([1, 7, 6])
                with incol1:
                    st.markdown("-------------------------------------------")
                    st.markdown(f"<div style='background-color:{bg_colors[i]}; padding:8px; border-radius:5px;'>{labels[i]}</div>", unsafe_allow_html=True)
                with incol2:
                    st.markdown("-------------------------------------------")
                    st.latex(expressions[i])
                with incol3:
                    st.write("")
                
            st.markdown("""
                        <br>
                        <h4 style='
                            color: #1E90FF; 
                            font-family: "Comic Sans MS"; 
                            font-weight: bold;'>
                            📌 Aturan Dasar Turunan
                        </h4>
                """, unsafe_allow_html=True)
            
            labels2 = ["1", "2", "3", "4", "5", "6"]
            name = ["Konstanta", "FungsiPangkat", "Penjumlahan/Pengurangan", "Perkalian", "Pembagian", "Rantai (Chain Rule)"]
            expressions2 = [
                r"\frac{d}{dx}[c] = 0",
                r"\frac{d}{dx}[x^n] = n x^{n-1}",
                r"\frac{d}{dx}[f(x) \pm g(x)] = f'(x) \pm g'(x)",
                r"\frac{d}{dx}[f(x) \cdot g(x)] = f'(x)g(x) + f(x)g'(x)",
                r"\frac{d}{dx} \left[ \frac{f(x)}{g(x)} \right] = \frac{f'(x)g(x) - f(x)g'(x)}{[g(x)]^2}",
                r"\frac{d}{dx}[f(g(x))] = f'(g(x)) \cdot g'(x)"
            ]

            bg_colors2 = ["#1E90FF", "#FF7F50", "#1E90FF", "#FF7F50", "#1E90FF", "#FF7F50"]  # Alternating background colors

            for i in range(len(labels2)):
                incol4, incol5, incol6 = st.columns([1, 6, 8])
                with incol4:
                    st.markdown("-------------------------------------------")
                    st.markdown(f"<div style='background-color:{bg_colors2[i]}; padding:8px; border-radius:5px;'>{labels2[i]}</div>", unsafe_allow_html=True)
                with incol5:
                    st.markdown("-------------------------------------------")
                    st.latex(name[i])
                with incol6:
                    st.markdown("-------------------------------------------")
                    st.latex(expressions2[i])
            
        with col4:
            # Fitur interaktif turunan fungsi
            st.markdown("""
                        <h4 style='
                            color: #1E90FF; 
                            font-family: "Comic Sans MS"; 
                            font-weight: bold;'>
                            🧮 Evaluasi Fungsi & Turunan
                        </h4>
                        
                        <p style='
                            font-size:16px; 
                            color:#444; 
                            font-family: "Comic Sans MS";'>
                            Masukkan fungsi f(x), lalu tekan enter
                        </p>
                """, unsafe_allow_html=True)
            fungsi_input2 = st.text_input("(Contoh 3*x^2 - 5*x + 8)", value="0", key="diff")
            if fungsi_input2:
                    try:
                        x = sp.Symbol('x')
                        ekspresi2 = sp.sympify(fungsi_input2)
                        
                        st.latex(fr"f(x) = {sp.latex(ekspresi2)}")
                        
                        diff_ekspresi = sp.diff(ekspresi2, x)
                        
                        st.latex(fr"f'(x) = {sp.latex(diff_ekspresi)}")

                        val = st.slider("Pilih nilai x", -20, 20, 1, key= "diff_slider")
                        
                        if st.button("Hitung", key="diff_hitung"):
                            hasil_turunan = diff_ekspresi.subs(x, val)
                            st.write("Hasil : ")
                            st.latex(fr"f'({val}) = {hasil_turunan} = {hasil_turunan.evalf():.3f}")
                            st.markdown(f"""
                            <div style='
                                background-color: #f9fcff;
                                border-left: 4px solid #1E90FF;
                                padding: 12px 18px;
                                border-radius: 6px;
                                font-family: "Comic Sans MS", cursive;
                                color: #333;
                                font-size: 16px;
                                line-height: 1.6;
                                margin-top: 10px;
                            '>
                                📍 Pada x = {val}, nilai turunan <strong>f'(x)</strong> = <strong>{hasil_turunan}</strong>
                            </div>
                            <br>
                            """, unsafe_allow_html=True)

                    except Exception as e:
                        st.error("❌ Ekspresi tidak valid. Gunakan format Python, contoh: 3*x**2 + 2*x - 5")
                        
            if st.button("Clear", key="clr3"):
                fungsi_input2 = ""
                        
            st.markdown("""
                <br>
                <div style='
                    background-color: #e6f0fa;
                    padding: 15px 20px;
                    border-left: 6px solid #1E90FF;
                    border-radius: 8px;
                    font-family: "Comic Sans MS", cursive;
                    color: #1E2A38;
                    font-size: 16px;
                    box-shadow: 2px 2px 8px rgba(30, 144, 255, 0.2);
                    margin-bottom: 10px;
                '>
                    💡 Kamu bisa melakukan latihan kecil Turunan dengan mengklik panah di bawah ini!
                </div>
            """, unsafe_allow_html=True)
            
            # Kuis Turunan
            with st.expander("🧠 Kuis Turunan"):

                # Soal 1 Turunan
                st.markdown("**1. Turunan dari f(x) = 3x^2 adalah ...**")
                soal6 = st.radio("Pilih jawaban", ["--Pilih salah satu--", "6x", "9x", "3x"], key="tur1")
                if soal6:
                    if soal6 == "6x":
                        st.success("✅ Benar! Aturan pangkat: 3x² → 2 × 3x = 6x.")
                    elif soal6 in ["9x", "3x"]:
                        st.error("❌ Salah. Gunakan aturan turunan fungsi pangkat: ")
                        st.latex(r"nx^{n-1}")
                    else:
                        st.info("Silakan pilih jawaban terlebih dahulu.")

                # Soal 2 Turunan
                st.markdown("**2. Jika f(x) = 4x^3 - 2x, maka f'(x) = ...**")
                soal7 = st.radio("Pilih jawaban", ["--Pilih salah satu--", "12x^2 - 2", "12x^2 - 1", "8x^2 - 2"], key="tur2")
                if soal7:
                    if soal7 == "12x^2 - 2":
                        st.success("✅ Tepat! Turunan: 4x³ → 12x² dan -2x → -2.")
                    elif soal7 in ["12x^2 - 1", "8x^2 - 2"]:
                        st.error("❌ Salah. Hitung turunan masing-masing suku dengan benar.")
                    else:
                        st.info("Silakan pilih jawaban terlebih dahulu.")

                # Soal 3 Turunan
                # Soal 3 Turunan (Pengganti)
                st.markdown("**3. Jika f(x) = sin(x), maka f'(x) = ...**")
                soal8 = st.radio("Pilih jawaban", ["--Pilih salah satu--", "A. cos(x)", "B. -cos(x)", "C. sin(x)"], key="tur3")

                if soal8:
                    if soal8 == "A. cos(x)":
                        st.success("✅ Benar! Turunan dari \\( \\sin(x) \\) adalah \\( \\cos(x) \\).")
                        st.latex(r"f'(x) = \cos(x)")
                    elif soal8 in ["B. -cos(x)", "C. sin(x)"]:
                        st.error("❌ Salah. Coba ingat kembali aturan turunan fungsi trigonometri dasar.")
                        st.latex(r"\frac{d}{dx}[\sin(x)] = \cos(x)")
                    else:
                        st.info("Silakan pilih jawaban terlebih dahulu.")
                        
    with tab3:
        col5, col6 = st.columns(2)
        
        with col5:
            # Materi Integral 
            st.markdown(""" 
                    <h3 style='
                        color: #FF7F50; 
                        font-family: "Comic Sans MS"; 
                        font-weight: bold;'>
                        📘 Integral Sederhana
                    </h3>
                """, unsafe_allow_html=True)
            
            st.markdown("""
                            <h4 style='
                                color: #1E90FF; 
                                font-family: "Comic Sans MS"; 
                                font-weight: bold;'>
                                📌 Pengertian Integral
                            </h4>
                                
                            <div style='
                                background-color: #f4faff;
                                padding: 12px 18px;
                                border-left: 5px solid #1E90FF;
                                border-radius: 8px;
                                font-family: "Comic Sans MS", cursive;
                                color: #333;
                                font-size: 16px;
                                line-height: 1.6;
                                box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                                margin-bottom: 12px;
                                width: 80%;
                            '>
                                <strong>Integral</strong> adalah kebalikan dari turunan dan digunakan untuk menghitung luas di bawah kurva, luas area, volume, dan lain-lain.
                            </div>
                    """, unsafe_allow_html=True)
            
            st.markdown("""
                            <br>
                            <h4 style='
                                color: #1E90FF; 
                                font-family: "Comic Sans MS"; 
                                font-weight: bold;'>
                                📌 Integral Tentu
                            </h4>
                            
                            <p style='
                                font-size:17px; 
                                color:#FF7F50; 
                                font-family: "Comic Sans MS";'>
                                <b>Notasi Umum:</b>                           
                            </p>  
                    """, unsafe_allow_html=True)
            st.latex(r"""
                \int_{a}^{b} f(x)\, dx = F(b) - F(a) \\
                \text{dengan} \quad F'(x) = f(x)
            """)
            st.markdown("""
                    <div style='
                        background-color: #f4faff;
                        padding: 20px;
                        border-left: 6px solid #1E90FF;
                        border-radius: 10px;
                        font-family: "Comic Sans MS", cursive;
                        color: #333;
                        font-size: 16px;
                        line-height: 1.7;
                        box-shadow: 1px 1px 8px rgba(0,0,0,0.05);
                        margin-bottom: 20px;
                        width: 80%;
                    '>
                        <strong>Di sini:</strong><br>
                        🔹 f(x) adalah fungsi yang diintegralkan<br>
                        🔹 F(x) adalah fungsi asal (fungsi anti-turunan)<br>
                        🔹 dx adalah variabel terhadap mana fungsi diintegralkan<br>
                        🔹 a adalah batas bawah<br>
                        🔹 b adalah batas atas
                    </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
                    <p style='
                            font-size:17px; 
                            color:#FF7F50; 
                            font-family: "Comic Sans MS";'>
                            <b>Pengertian:</b>                           
                    </p>    
                     
                    <div style='
                            background-color: #f4faff;
                            padding: 12px 18px;
                            border-left: 5px solid #1E90FF;
                            border-radius: 8px;
                            font-family: "Comic Sans MS", cursive;
                            color: #333;
                            font-size: 16px;
                            line-height: 1.6;
                            box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                            margin-bottom: 12px;
                            width: 80%;
                        '>
                            <strong>Integral Tentu</strong> adalah suatu operasi matematika yang digunakan untuk menghitung luas area di bawah kurva dari suatu fungsi f(x), pada interval tertentu, yaitu dari x=a hingga x=b.
                    </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
                            <br>
                            <h4 style='
                                color: #1E90FF; 
                                font-family: "Comic Sans MS"; 
                                font-weight: bold;'>
                                📌 Integral Tak Tentu
                            </h4>
                            
                            <p style='
                                font-size:17px; 
                                color:#FF7F50; 
                                font-family: "Comic Sans MS";'>
                                <b>Notasi Umum:</b>                           
                            </p>  
                    """, unsafe_allow_html=True)
            st.latex(r"\int f(x)\,dx = F(x) + C")
            st.markdown("""
                    <div style='
                        background-color: #f4faff;
                        padding: 20px;
                        border-left: 6px solid #1E90FF;
                        border-radius: 10px;
                        font-family: "Comic Sans MS", cursive;
                        color: #333;
                        font-size: 16px;
                        line-height: 1.7;
                        box-shadow: 1px 1px 8px rgba(0,0,0,0.05);
                        margin-bottom: 20px;
                        width: 80%;
                    '>
                        <strong>Di sini:</strong><br>
                        🔹 f(x) adalah fungsi yang diintegralkan<br>
                        🔹 F(x) adalah fungsi asal (fungsi anti-turunan)<br>
                        🔹 dx adalah variabel terhadap mana fungsi diintegralkan<br>
                        🔹 C adalah konstanta integrasi
                    </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
                    <p style='
                            font-size:17px; 
                            color:#FF7F50; 
                            font-family: "Comic Sans MS";'>
                            <b>Pengertian:</b>                           
                    </p>    
                     
                    <div style='
                            background-color: #f4faff;
                            padding: 12px 18px;
                            border-left: 5px solid #1E90FF;
                            border-radius: 8px;
                            font-family: "Comic Sans MS", cursive;
                            color: #333;
                            font-size: 16px;
                            line-height: 1.6;
                            box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                            margin-bottom: 12px;
                            width: 80%;
                        '>
                            <strong>Integral Tak Tentu</strong> adalah proses anti-turunan, yaitu mencari fungsi asal dari suatu turunan. Hasilnya adalah fungsi umum, ditambah dengan konstanta integrasi + 𝐶, karena turunan dari suatu fungsi konstan adalah nol.
                    </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
                            <br>
                            <h4 style='
                                color: #1E90FF; 
                                font-family: "Comic Sans MS"; 
                                font-weight: bold;'>
                                📌 Aplikasi Nyata Integral 
                            </h4>
                            
                            <div style='
                                background-color: #f4faff;
                                padding: 12px 18px;
                                border-left: 5px solid #1E90FF;
                                border-radius: 8px;
                                font-family: "Comic Sans MS", cursive;
                                color: #333;
                                font-size: 16px;
                                line-height: 1.6;
                                box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                                margin-bottom: 12px;
                                width: 80%;
                            '>
                                <strong>1. Mencari Posisi dari Kecepatan</strong><br>Dalam fisika, jika diketahui fungsi kecepatan terhadap waktu v(t), maka posisi s(t) bisa didapat dari integral tak tentu.<br><br>Contoh:<br>Diketahui: v(t) = 4t + 2<br>Ditanya: s(t) = ?
                            </div>
            """, unsafe_allow_html=True)
            
            incol7, incol8 = st.columns([3,1])
            
            with incol7:
                st.latex(r""" 
                        \begin{align*}
                            s(t) &= \int v(t) \, dt \\
                                &= \int (4t + 2) \, dt \\
                                &= \int 4t \, dt + \int 2 \, dt \\
                                &= 4 \cdot \frac{1}{2}t^2 + 2t + C \\
                                &= 2t^2 + 2t + C
                        \end{align*} 
                """)
            with incol8:
                st.write("")
                
            st.markdown("""
                            <div style='
                                background-color: #f4faff;
                                padding: 12px 18px;
                                border-left: 5px solid #1E90FF;
                                border-radius: 8px;
                                font-family: "Comic Sans MS", cursive;
                                color: #333;
                                font-size: 16px;
                                line-height: 1.6;
                                box-shadow: 1px 1px 4px rgba(0,0,0,0.05);
                                margin-bottom: 12px;
                                width: 80%;
                            '>
                                <strong>2. Mencari Fungsi dari Laju Perubahan Populasi / Pertumbuhan</strong><br>Dalam biologi atau ekonomi, jika diketahui laju pertumbuhan suatu variabel, kita bisa cari nilai total/populasinya.<br><br>Contoh:<br>Jika diketahui laju pertumbuhan populasi adalah P′(t)=100e^0.05t, maka populasi?
                            </div>
            """, unsafe_allow_html=True)
            incol9, incol10 = st.columns([4,1])
            
            with incol9:
                st.latex(r""" 
                        \begin{align*}
                        P(t) &= \int P'(t) \, dt \\
                            &= \int 100e^{0.05t} \, dt \\
                            &= 100 \cdot \int e^{0.05t} \, dt \\
                            &= 100 \cdot \frac{1}{0.05} e^{0.05t} + C \\
                            &= 2000 e^{0.05t} + C
                        \end{align*} 
                """)
            with incol10:
                st.write("")
            
            st.markdown("""
                        <br>
                        <h4 style='
                            color: #1E90FF; 
                            font-family: "Comic Sans MS"; 
                            font-weight: bold;'>
                            📌 Aturan Dasar Integral Tak Tentu
                        </h4>
                """, unsafe_allow_html=True)
            
            labels3 = ["1", "2", "3", "4", "5", "6"]
            name2 = ["xⁿ", "1/x", "eˣ", "aˣ(a > 0 dan a ≠ 1)", "sin(x)", "cos(x)"]
            expressions3 = [
                r"\int x^n \, dx = \frac{1}{n+1} x^{n+1} + C \quad \text{(untuk } n \neq -1\text{)}",
                r"\int \frac{1}{x} \, dx = \ln|x| + C",
                r"\int e^x \, dx = e^x + C",
                r"\int a^x \, dx = \frac{1}{\ln a} a^x + C",
                r"\int \sin x \, dx = -\cos x + C",
                r"\int \cos x \, dx = \sin x + C"
            ]

            bg_colors3 = ["#1E90FF", "#FF7F50", "#1E90FF", "#FF7F50", "#1E90FF", "#FF7F50"]  

            for i in range(len(labels3)):
                incol11, incol12, incol13 = st.columns([1, 4, 8])
                with incol11:
                    st.markdown("-------------------------------------------")
                    st.markdown(f"<div style='background-color:{bg_colors3[i]}; padding:8px; border-radius:5px;'>{labels3[i]}</div>", unsafe_allow_html=True)
                with incol12:
                    st.markdown("-------------------------------------------")
                    st.latex(name2[i])
                with incol13:
                    st.markdown("-------------------------------------------")
                    st.latex(expressions3[i])
    
        with col6:
            # Fitur interaktif integral
            st.markdown("""
                        <br>
                        <h4 style='
                            color: #1E90FF; 
                            font-family: "Comic Sans MS"; 
                            font-weight: bold;'>
                            🧮 Evaluasi Integral Tentu 
                        </h4>
                        
                        <p style='
                            font-size:16px; 
                            color:#444; 
                            font-family: "Comic Sans MS";'>
                            Masukkan fungsi f(x), lalu tekan enter
                        </p>
                """, unsafe_allow_html=True)

            func_input = st.text_input("(Contoh 3*x^2 - 5*x + 8):", value="x**2")
            x = sp.Symbol('x')
            f = sp.sympify(func_input)
            st.latex(fr"f(x) = {sp.latex(f)}")
            a = st.number_input("Batas bawah (a):", value=0)
            b = st.number_input("Batas atas (b):", value=2)

            if st.button("Hitung", key="int_hitung"):

                try:
                    integral = sp.integrate(f, (x, a, b))
                    latex_result = sp.latex(sp.Integral(f, (x, a, b)))
                    latex_value = sp.latex(integral)

                    st.latex(rf"{latex_result} = {latex_value}")
                    st.markdown(f"""
                        <div style='
                            background-color: #f9fcff;
                            border-left: 4px solid #1E90FF;
                            padding: 12px 18px;
                            border-radius: 6px;
                            font-family: "Comic Sans MS", cursive;
                            color: #333;
                            font-size: 16px;
                            line-height: 1.6;
                            margin-top: 10px;
                        '>
                            Hasil Integral dari <strong>x = {a}</strong> ke <strong>x = {b}</strong>, untuk fungsi <strong>f(x) = {func_input}</strong> adalah: <strong>{integral}</strong>
                        </div>
                        <br>
                    """, unsafe_allow_html=True)

                except Exception as e:
                    st.error(f"Terjadi kesalahan dalam menghitung: {e}")
                    
            if st.button("Clear", key="clr4"):
                func_input = ""
                
            st.markdown("""
                <br>
                <div style='
                    background-color: #e6f0fa;
                    padding: 15px 20px;
                    border-left: 6px solid #1E90FF;
                    border-radius: 8px;
                    font-family: "Comic Sans MS", cursive;
                    color: #1E2A38;
                    font-size: 16px;
                    box-shadow: 2px 2px 8px rgba(30, 144, 255, 0.2);
                    margin-bottom: 10px;
                '>
                    💡 Kamu bisa melakukan latihan kecil Integral dengan mengklik panah di bawah ini!
                </div>
            """, unsafe_allow_html=True)
            
            # Kuis Integral
            with st.expander("🧠 Kuis Integral"):

                # Soal 1 Integral
                st.markdown("**1. Integral dari fungsi dibawah ini adalah ...**")
                st.latex(r"f(x) = 3x^2")
                soal1 = st.radio("Pilih jawaban", ["--Pilih salah satu--", "x^3 + C", "x^2 + C", "x^4 + C"], key="int1")
                if soal1:
                    if soal1 == "x^3 + C":
                        st.success("✅ Benar! \\( \\int 3x^2 \\, dx = x^3 + C \\)")
                        st.latex(r"\int 3x^2 \, dx = \frac{3}{3}x^3 + C = x^3 + C")
                    elif soal1 in ["x^2 + C", "x^4 + C"]:
                        st.error("❌ Salah. Gunakan aturan integral pangkat:")
                        st.latex(r"\int x^n \, dx = \frac{1}{n+1}x^{n+1} + C")
                    else:
                        st.info("Silakan pilih jawaban terlebih dahulu.")

                # Soal 2 Integral
                st.markdown("**2. Apa hasil dari...**")
                st.latex(r"\int 2x + 5\,dx ")
                soal2 = st.radio("Pilih jawaban", ["--Pilih salah satu--", "x^2 + 5x + C", "2x^2 + 5x + C", "x^2 + 5 + C"], key="int2")
                if soal2:
                    if soal2 == "x^2 + 5x + C":
                        st.success("✅ Betul! Integral dihitung per suku.")
                        st.latex(r"\int (2x + 5)\, dx = \int 2x\, dx + \int 5\, dx = x^2 + 5x + C")
                    elif soal2 in ["2x^2 + 5x + C", "x^2 + 5 + C"]:
                        st.error("❌ Salah. Coba hitung masing-masing suku:")
                        st.latex(r"\int 2x\, dx = x^2, \quad \int 5\, dx = 5x")
                    else:
                        st.info("Silakan pilih jawaban terlebih dahulu.")

                # Soal 3 Integral – Soal Teori Pilihan Ganda
                st.markdown("**3. Apa yang dimaksud dengan integral tak tentu?**")
                soal3 = st.radio("Pilih jawaban", [
                    "--Pilih salah satu--",
                    "A. Integral dengan batas atas dan bawah",
                    "B. Integral yang menghasilkan fungsi umum + C",
                    "C. Integral yang digunakan untuk menghitung luas di bawah kurva"
                ], key="int3")

                if soal3:
                    if soal3 == "B. Integral yang menghasilkan fungsi umum + C":
                        st.success("✅ Benar! Integral tak tentu menghasilkan fungsi asli dan ditambah konstanta C.")
                        st.latex(r"\int f(x)\, dx = F(x) + C")
                    elif soal3 in [
                        "A. Integral dengan batas atas dan bawah",
                        "C. Integral yang digunakan untuk menghitung luas di bawah kurva"
                    ]:
                        st.error("❌ Salah. Itu merupakan ciri dari integral tentu.")
                        st.markdown("Integral **tak tentu** tidak memiliki batas dan hasilnya berupa fungsi, bukan angka.")
                        st.latex(r"\int f(x)\, dx = F(x) + C")
                    else:
                        st.info("Silakan pilih jawaban terlebih dahulu.")
                        
                # Soal 4 Integral – Teori
                st.markdown("**4. Apa hasil dari integral tentu berikut?**")
                st.latex(r"\int_a^b f(x)\,dx")
                soal4 = st.radio("Pilih jawaban", [
                    "--Pilih salah satu--",
                    "A. Sebuah fungsi + C",
                    "B. Nilai pasti berupa angka",
                    "C. Konstanta C saja"
                ], key="int4")

                if soal4:
                    if soal4 == "B. Nilai pasti berupa angka":
                        st.success("✅ Betul! Integral tentu menghasilkan nilai spesifik.")
                        st.latex(r"\int_a^b f(x)\, dx = F(b) - F(a)")
                    elif soal4 in ["A. Sebuah fungsi + C", "C. Konstanta C saja"]:
                        st.error("❌ Salah. Itu berlaku untuk integral tak tentu.")
                        st.markdown("Ingat bahwa integral tentu selalu memiliki batas, dan hasil akhirnya berupa angka.")
                    else:
                        st.info("Silakan pilih jawaban terlebih dahulu.")

                # Soal 5 Integral – Hitungan
                st.markdown("**5. Hitung nilai dari integral tentu dibawah ini...**")
                st.latex(r"\int_0^2 (2x + 1)\, dx")
                soal5 = st.radio("Pilih jawaban", [
                    "--Pilih salah satu--",
                    "A. 4",
                    "B. 6",
                    "C. 8"
                ], key="int5")

                if soal5:
                    if soal5 == "B. 6":
                        st.success("✅ Tepat! Hitung masing-masing suku:")
                        st.latex(r"""
                            \int_0^2 (2x + 1)\, dx 
                            = \left[ x^2 + x \right]_0^2 
                            = (4 + 2) - (0 + 0) = 6
                        """)
                    elif soal5 in ["A. 4", "C. 8"]:
                        st.error("❌ Salah. Coba uraikan integralnya per suku dan evaluasi batasnya.")
                    else:
                        st.info("Silakan pilih jawaban terlebih dahulu.")
                            
    if st.button("🏠 Beranda", key="beranda"):
        st.session_state['halaman'] = "Beranda"