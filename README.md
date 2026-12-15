

Pemodelan Dinamika Rotor Kipas Angin Menggunakan Metode RK4
Informasi Proyek
Judul: Pemodelan Komprehensif dan Analisis Numerik Dinamika Rotor Kipas Angin: Perlambatan Rotasi, Getaran Akibat Ke penghitungan Massa, dan Simulasi Menggunakan Metode Runge-Kutta Orde Empat.

Penulis:

Ahmad Haidar Muiz (2042261102)
Devi Putra Setiawan (2042261107)
Program Studi: Teknologi Rekayasa Instrumentasi
Fakultas: Vokasi
Institusi: Institut Teknologi Sepuluh Nopember

1. Deskripsi Proyek
Proyek ini membahas pemodelan dinamika rotasi dan karakteristik getaran rotor pada sistem kipas angin menggunakan metode numerik Runge-Kutta orde empat (RK4).

Penelitian mencakup dua model utama:

Dinamika Rotasi: Menganalisis perlambatan kecepatan sudut rotor akibat torsi hambatan viskos dan aerodinamis setelah sumber daya motor terputus.
Getaran Rotor: Menganalisis respon getaran lateral akibat keserasian massa menggunakan model rotor Jeffcott.
Simulasi dikembangkan menggunakan Python dan hasilnya divisualisasikan melalui dashboard Streamlit.

2. Metode yang Digunakan
Metode dan tahapan komputasi yang digunakan dalam proyek ini meliputi:

Pemodelan persamaan dinamika rotasi berdasarkan torsi hambatan viskos dan aerodinamis.
Pemodelan getaran rotor Jeffcott dengan dua derajat kebebasan, yaitu arah X dan Y.
Integrasi numerik menggunakan metode Runge-Kutta orde empat (RK4).
Verifikasi solusi numerik terhadap solusi analitik pada model dinamika rotasi.
Pengujian konsistensi fisika, termasuk pemeriksaan penurunan kecepatan sudut dan energi kinetik.
Analisis konvergensi berdasarkan variasi langkah waktu.
Eksperimen numerik dengan variasi koefisien redaman viskos dan hambatan aerodinamis.
Validasi silang hasil komputasi Python dan MATLAB.
3. Simulasi Parameter
Model Rotasi
Parameter	Nilai
Momen inersia	1,2 × 10⁻⁴ kg m²
Redaman viskos	1,0 × 10⁻⁴ N ms/rad
Koefisien aerodinamika	7,68 × 10⁻⁷ N m s²/rad²
Kecepatan awal	10500 RPM
Durasi simulasi	2 detik
Kecepatan sudut awal diperoleh melalui konversi dari RPM:

ω
0
=
2
π
n
0
60
ω 
0
​
 = 
60
2 π n 
0
​
 
​
 
Dengan kecepatan awal 10500 RPM, diperoleh kecepatan sudut awal sebesar 1099.5574 rad/s.

Model Getaran
Parameter	Nilai
Massa efektif	1,8581 kg
Redaman	22,0293 N s/m
Kekakuan	38804.7144 N/m
Ke kelemahan massa	1,0752 × 10⁻⁴ kg m
Sudut fase	π/6 radian
Tingkat sudut	40π rad/s
Durasi simulasi	1,5 detik
Langkah waktu	0,0005 detik
Catatan: Parameter model rotasi dan model getaran berasal dari sumber penelitian yang berbeda. Keduanya digunakan sebagai parameter acuan untuk masing-masing subsistem pemodelan, bukan sebagai satu set parameter hasil identifikasi eksperimental pada kipas angin yang sama.

4. Hasil Simulasi
Hasil simulasi utama meliputi:

Besaran	Hasil
Daya sudut awal rotor	1099,5574 rad/detik
Daya sudut akhir rotor	26,4573 rad/detik
Perpindahan maksimum arah X	0,237993 mm
Perpindahan maksimum arah Y	0,232828 mm
Galat maksimum RK4 terhadap solusi analitik	1,0236 × 10⁻⁹ rad/s
4.1 Pengaruh Variasi Redaman Viskos
Pengujian dilakukan menggunakan tiga variasi koefisien redaman viskos.

Koefisien redaman, B (N ms/rad)	Kecepatan sudut pada t = 2 s (rad/s)
0,5 × 10⁻⁴	45.299
1.0 × 10⁻⁴	26.457
1,5 × 10⁻⁴	14.634
Hasil menunjukkan bahwa peningkatan koefisien redaman viskos menghasilkan penurunan kecepatan sudut akhir yang lebih besar pada rentang parameter yang diuji.

4.2 Pengaruh Variasi Hambatan Aerodinamis
Pengujian dilakukan menggunakan tiga variasi koefisien hambatan aerodinamis.

Koefisien aerodinamis, kL (N m s²/rad²)	Kecepatan sudut pada t = 2 s (rad/s)
3,84 × 10⁻⁷	46.935
7,68 × 10⁻⁷	26.457
11,52 × 10⁻⁷	18.420
Hasil menunjukkan bahwa peningkatan koefisien hambatan aerodinamis juga menghasilkan penurunan kecepatan sudut akhir.

5. Verifikasi dan Validasi Numerik
5.1 Verifikasi terhadap Solusi Analitik
Hasil integrasi RK4 pada model rotasi dibandingkan dengan solusi analitik. Galat maksimum yang diperoleh adalah:

E
maks
⁡
=
1.0236
×
10
−
9
 rad/s
E 
maksimum​​
​
 =1.0236×1 0 
− 9
  rad/s
Nilai tersebut menunjukkan kesamaan numerik yang sangat tinggi antara hasil RK4 dan solusi analitik untuk model rotasi dengan parameter yang digunakan.

5.2 Analisis Konvergensi
Konvergensi diuji menggunakan tiga variasi ukuran langkah waktu.

Langkah waktu, Δt (s)	Galat maksimum (rad/s)
0,00100	1.6372 × 10⁻⁸
0,00050	1.0236 × 10⁻⁹
0,00025	6,3324 × 10⁻¹¹
Galat numerik menurun ketika ukuran langkah waktu diperkecil. Hasil ini menunjukkan perilaku konvergensi pada pengukuran model rotasi.

5.3 Validasi Silang Python dan MATLAB
Hasil implementasi Python dibandingkan dengan hasil implementasi MATLAB menggunakan persamaan, parameter, kondisi awal, dan langkah waktu yang sama.

Untuk model rotasi, hasil perbandingan menunjukkan:

Besaran validasi	Nilai
Jumlah titik data	4001
Durasi simulasi	2.0000 detik
RMSE kecepatan sudut	1,1670 × 10⁻¹³ rad/s
Galat kecepatan maksimum sudut	3,4106 × 10⁻¹³ rad/s
RMSE posisi sudut	3,3379 × 10⁻¹³ rad
Galat maksimum posisi sudut	7,9581 × 10⁻¹³ rad
Untuk model getaran, hasil perbandingan menunjukkan:

Besaran validasi	Nilai
RMSE berpindah X	8,4500 × 10⁻¹⁹ m
Galat maksimum perpindahan X	3,7693 × 10⁻¹⁸ m
RMSE pindah Y	8,4672 × 10⁻¹⁹ m
Galat maksimum perpindahan Y	3,5592 × 10⁻¹⁸ m
Kecepatan RMSE X	1,0859 × 10⁻¹⁶ m/s
RMSE kecepatan Y	1,0995 × 10⁻¹⁶ m/s
Validasi silang ini menunjukkan konsistensi hasil komputasi antara Python dan MATLAB. Hasil tersebut merupakan validasi numerik, bukan validasi eksperimental terhadap kipas angin fisik.

6. Struktur Repositori
simulasi-dinamika-rotor-kipas-angin/
│
├── simulasi_kipas_rk4.py
├── dashboard.py
├── requirements.txt
├── README.md
│
├── data_rotasi.csv
├── data_getaran.csv
├── hasil_konvergensi.csv
├── hasil_eksperimen_parameter.csv
│
└── grafik hasil simulasi:
    ├── grafik_1_rotasi.png
    ├── grafik_2_getaran.png
    ├── grafik_3_orbit.png
    ├── grafik_4_variasi_redaman.png
    └── grafik_5_variasi_aerodinamis.png
Keterangan file utama:

File	Fungsi
simulasi_kipas_rk4.py	Program utama simulasi dinamika rotasi dan getaran rotor menggunakan RK4
dashboard.py	Program dashboard visualisasi hasil simulasi menggunakan Streamlit
requirements.txt	Daftar pustaka Python yang diperlukan
data_rotasi.csv	Data hasil simulasi dinamika rotasi
data_getaran.csv	Data hasil simulasi getaran rotor
hasil_konvergensi.csv	Pengujian konvergensi data menggunakan metode RK4
hasil_eksperimen_parameter.csv	Data eksperimen numerik variasi parameter
grafik_1_rotasi.png	Grafik perlambatan kecepatan sudut rotor
grafik_2_getaran.png	Grafik respon getaran rotor arah X dan Y
grafik_3_orbit.png	Grafik orbit rotor pada bidang XY
grafik_4_variasi_redaman.png	Grafik pengaruh variasi redaman viskos
grafik_5_variasi_aerodinamis.png	Grafik pengaruh variasi hambatan aerodinamis
7. Instalasi dan Cara Jangkauan
Pastikan Python sudah terinstal di komputer.

7.1 Instalasi Pustaka
Buka terminal pada direktori repositori, kemudian jalankan:

pip install -r requirements.txt
7.2 Gerakan Simulasi Program
Jalankan program utama:

python simulasi_kipas_rk4.py
Program menjalankan perhitungan dinamika rotasi dan getaran rotor sesuai implementasi yang tersedia.

7.3 Menjalankan Dasbor
Jalankan dasbor Streamlit:

streamlit run dashboard.py
Setelah perintah dijalankan, buka alamat lokal yang ditampilkan pada terminal untuk melihat dashboard hasil simulasi.

8. Teknologi yang Digunakan
Teknologi	Kegunaan
Python	Pemodelan dan simulasi numerik
NumPy	Operasi numerik
Pandas	Pengolahan data simulasi
Matplotlib	Pendukung visualisasi
Streamlit	Visualisasi dashboard hasil simulasi
MATLAB	Validasi silang hasil komputasi
GNUplot	Pembuatan grafik hasil simulasi
Arduino Uno	Platform integrasi instrumentasi
MPU6050	Pembacaan percepatan tiga sumbu
Rotary Encoder KY-040	kan pulsa putaran
Wokwi	Simulasi rangkaian dan instrumentasi
9. Integrasi Instrumentasi
Integrasi instrumentasi dikembangkan menggunakan Arduino Uno, MPU6050, dan rotary encoder KY-040.

Arduino Uno digunakan sebagai platform sensor pembacaan.
MPU6050 digunakan untuk memperoleh data percepatan pada sumbu X, Y, dan Z.
Rotary Encoder KY-040 digunakan untuk membaca pulsa putaran rotor dan meniru kecepatan rotasi.
Wokwi digunakan sebagai rangkaian simulasi lingkungan dan instrumentasi.
Berdasarkan pengujian encoder pada konfigurasi yang digunakan, diperoleh 105 pulsa untuk lima putaran. Nilai pulsa per putaran dihitung sebagai:

P
P
R
=
105
5
=
21
PPR​​= 
5
105
​
 =21
Nilai 21 pulsa per putaran berlaku untuk konfigurasi dan metode pembacaan encoder yang diuji.

Batasan instrumentasi: Pengujian dilakukan dalam lingkungan simulasi Wokwi. Data percepatan MPU6050 tidak sama dengan pengukuran perpindahan rotor secara langsung. Hasil simulasi sensor virtual juga tidak dapat dianggap sebagai hasil pengukuran kipas fisik.

10. Batasan Penelitian
Beberapa batasan dalam proyek ini adalah:

Parameter model rotasi dan model getaran berasal dari sumber penelitian yang berbeda.
Parameter model getaran mengacu pada sistem rotor-bearing dan bukan hasil identifikasi langsung pada kipas angin yang dimodelkan.
Validasi Python dan MATLAB menunjukkan konsistensi komputasi, bukan validasi eksperimental.
Integrasi instrumentasi dilakukan melalui simulasi Wokwi.
MPU6050 menghasilkan percepatan data, bukan pengukuran perpindahan rotor secara langsung.
Pengujian eksperimental menggunakan kipas angin fisik masih diperlukan untuk mendinginkan model terhadap kondisi nyata.
11. Referensi Utama
Chen dkk. (2026), Strategi Kontrol Komposit MRAC-Feedforward Bertingkat untuk Stabilisasi Tekanan Negatif Kipas Penyemaian Bertenaga Listrik , Pertanian , 16(21), 2302. DOI: 10.3390/agriculture16212302 .

Ogushi dkk. (2014), Studi Eksperimental tentang Karakteristik Getaran dan Kebisingan Motor Kipas Kecil , Transaksi JSME , 80(820), DR0383. DOI: 10.1299/transjsme.2014dr0383 .

Park dkk. (2017), Analisis Kinerja Komparatif Kipas Pendingin Motor Listrik dengan Berbagai Bentuk Ventilasi Masuk dan Bilah , Jurnal Internasional Mesin dan Sistem Fluida , 10(4), 394–403. DOI: 10.5293/IJFMS.2017.10.4.394 .

Quiroz-Bautista dkk. (2025), Implementasi Eksperimental Pengidentifikasi Aljabar untuk Parameter Ketidakseimbangan dalam Sistem Rotor-Bantalan , Frontiers in Mechanical Engineering , 11. DOI: 10.3389/fmech.2025.1553759 .

Catatan: Parameter simulasi diambil dari sumber penelitian yang berbeda dan digunakan sebagai parameter referensi komputasi. Validasi eksperimental langsung pada kipas angin fisik masih diperlukan.




