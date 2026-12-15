# Pemodelan Dinamika Rotor Kipas Angin Menggunakan Metode RK4

## Informasi Proyek

**Judul:** Pemodelan Komprehensif dan Analisis Numerik Dinamika Rotor Kipas Angin: Perlambatan Rotasi, Getaran Akibat Ketidakseimbangan Massa, dan Simulasi Menggunakan Metode Runge-Kutta Orde Empat.

**Penulis:**
- Ahmad Haidar Muiz (2042261102)
- Devi Putra Setiawan (2042261107)

**Program Studi:** Teknologi Rekayasa Instrumentasi

**Departemen:** Teknik Instrumentasi

**Fakultas:** Vokasi  

**Institusi:** Institut Teknologi Sepuluh Nopember

## 1. Deskripsi Proyek

Proyek ini membahas pemodelan dinamika rotasi dan karakteristik getaran rotor pada sistem kipas angin menggunakan metode numerik Runge-Kutta orde empat (RK4).

Penelitian mencakup dua model utama:

1. **Dinamika Rotasi:** Menganalisis perlambatan kecepatan sudut rotor akibat torsi hambatan viskos dan aerodinamis setelah sumber daya motor diputus.
2. **Getaran Rotor:** Menganalisis respons getaran lateral akibat ketidakseimbangan massa menggunakan model Jeffcott rotor.

Simulasi dikembangkan menggunakan Python dan hasilnya divisualisasikan melalui dashboard Streamlit.

## 2. Metode yang Digunakan

Metode dan tahapan komputasi yang digunakan dalam proyek ini meliputi:

1. Pemodelan persamaan dinamika rotasi berdasarkan torsi hambatan viskos dan aerodinamis.
2. Pemodelan getaran rotor Jeffcott dengan dua derajat kebebasan, yaitu arah X dan Y.
3. Integrasi numerik menggunakan metode Runge-Kutta orde empat (RK4).
4. Verifikasi solusi numerik terhadap solusi analitik.
5. Pengujian konsistensi fisika pada hasil simulasi.
6. Analisis konvergensi berdasarkan variasi langkah waktu.
7. Eksperimen numerik dengan variasi koefisien redaman viskos dan hambatan aerodinamis.
8. Validasi silang hasil komputasi menggunakan Python dan MATLAB.

## 3. Parameter Simulasi

### 3.1 Model Rotasi

| Parameter | Nilai | Satuan |
|---|---:|---|
| Momen inersia | 1.2 × 10⁻⁴ | kg m² |
| Redaman viskos | 1.0 × 10⁻⁴ | N m s/rad |
| Koefisien aerodinamis | 7.68 × 10⁻⁷ | N m s²/rad² |
| Kecepatan awal | 10500 | RPM |
| Durasi simulasi | 2 | s |

Kecepatan sudut awal dihitung menggunakan persamaan:

$$
\omega_0 = \frac{2\pi n_0}{60}
$$

Dengan kecepatan awal 10500 RPM, diperoleh:

$$
\omega_0 = 1099.5574 \text{ rad/s}
$$

### 3.2 Model Getaran

| Parameter | Nilai | Satuan |
|---|---:|---|
| Massa efektif | 1.8581 | kg |
| Redaman | 22.0293 | N s/m |
| Kekakuan | 38804.7144 | N/m |
| Ketidakseimbangan massa | 1.0752 × 10⁻⁴ | kg m |
| Sudut fase | π/6 | rad |
| Kecepatan sudut | 40π | rad/s |
| Durasi simulasi | 1.5 | s |
| Langkah waktu | 0.0005 | s |

**Catatan:** Parameter model rotasi dan model getaran berasal dari sumber penelitian yang berbeda. Keduanya digunakan sebagai parameter acuan untuk masing-masing subsistem pemodelan, bukan sebagai satu set parameter hasil identifikasi eksperimental pada kipas angin yang sama.

## 4. Hasil Simulasi

Hasil utama simulasi meliputi:

| Parameter | Hasil |
|---|---:|
| Kecepatan sudut awal rotor | 1099.5574 rad/s |
| Kecepatan sudut akhir rotor | 26.4573 rad/s |
| Perpindahan maksimum arah X | 0.237993065 mm |
| Perpindahan maksimum arah Y | 0.232828117 mm |
| Galat maksimum RK4 terhadap solusi analitik | 1.0236 × 10⁻⁹ rad/s |

### 4.1 Pengaruh Variasi Redaman Viskos

Pengujian dilakukan menggunakan tiga variasi koefisien redaman viskos.

| Koefisien Redaman (B) | Kecepatan Sudut Akhir (rad/s) |
|---:|---:|
| 0.5 × 10⁻⁴ | 45.299 |
| 1.0 × 10⁻⁴ | 26.457 |
| 1.5 × 10⁻⁴ | 14.634 |

Hasil menunjukkan bahwa peningkatan koefisien redaman viskos menghasilkan penurunan kecepatan sudut akhir yang lebih besar pada rentang parameter yang diuji.

### 4.2 Pengaruh Variasi Hambatan Aerodinamis

Pengujian dilakukan menggunakan tiga variasi koefisien hambatan aerodinamis.

| Koefisien Aerodinamis (kL) | Kecepatan Sudut Akhir (rad/s) |
|---:|---:|
| 3.84 × 10⁻⁷ | 46.935 |
| 7.68 × 10⁻⁷ | 26.457 |
| 11.52 × 10⁻⁷ | 18.420 |

Hasil menunjukkan bahwa peningkatan koefisien hambatan aerodinamis juga menghasilkan penurunan kecepatan sudut akhir.

## 5. Verifikasi dan Validasi Numerik

### 5.1 Verifikasi terhadap Solusi Analitik

Hasil integrasi RK4 pada model rotasi dibandingkan dengan solusi analitik.

Galat maksimum yang diperoleh:

$$
E_{\max} = 1.0236 \times 10^{-9} \text{ rad/s}
$$

Nilai tersebut menunjukkan kesesuaian numerik yang sangat tinggi antara hasil RK4 dan solusi analitik pada model rotasi.

### 5.2 Pengujian Konsistensi Fisika

Pengujian konsistensi fisika dilakukan melalui beberapa pemeriksaan:

1. Kecepatan sudut rotor terus menurun selama proses perlambatan.
2. Energi kinetik rotasi terus menurun.
3. Kecepatan sudut tetap bernilai positif selama simulasi.
4. Frekuensi alami sistem sesuai dengan parameter massa dan kekakuan yang digunakan.

Hasil pemeriksaan pada program menunjukkan bahwa kondisi tersebut terpenuhi.

### 5.3 Analisis Konvergensi

Konvergensi diuji menggunakan tiga variasi ukuran langkah waktu.

| Langkah Waktu (Δt) | Galat Maksimum (rad/s) |
|---:|---:|
| 0.00100 | 1.6372 × 10⁻⁸ |
| 0.00050 | 1.0236 × 10⁻⁹ |
| 0.00025 | 6.3324 × 10⁻¹¹ |

Galat numerik menurun ketika ukuran langkah waktu diperkecil. Hasil ini menunjukkan perilaku konvergensi metode RK4 pada pengujian model rotasi.

### 5.4 Validasi Silang Python dan MATLAB

Hasil implementasi Python dibandingkan dengan hasil implementasi MATLAB menggunakan persamaan, parameter, kondisi awal, dan langkah waktu yang sama.

**Hasil validasi model rotasi:**

| Parameter | Nilai |
|---|---:|
| Jumlah titik data | 4001 |
| Durasi simulasi | 2.0000 s |
| RMSE kecepatan sudut | 1.1670 × 10⁻¹³ rad/s |
| Galat maksimum kecepatan sudut | 3.4106 × 10⁻¹³ rad/s |
| RMSE posisi sudut | 3.3379 × 10⁻¹³ rad |
| Galat maksimum posisi sudut | 7.9581 × 10⁻¹³ rad |

**Hasil validasi model getaran:**

| Parameter | Nilai |
|---|---:|
| RMSE perpindahan X | 8.4500 × 10⁻¹⁹ m |
| Galat maksimum perpindahan X | 3.7693 × 10⁻¹⁸ m |
| RMSE perpindahan Y | 8.4672 × 10⁻¹⁹ m |
| Galat maksimum perpindahan Y | 3.5592 × 10⁻¹⁸ m |
| RMSE kecepatan X | 1.0859 × 10⁻¹⁶ m/s |
| RMSE kecepatan Y | 1.0995 × 10⁻¹⁶ m/s |

Validasi silang menunjukkan konsistensi hasil komputasi antara Python dan MATLAB. Hasil tersebut merupakan validasi numerik, bukan validasi eksperimental terhadap kipas angin fisik.

## 6. Struktur Repository

```text
simulasi-dinamika-rotor-kipas-angin/
│
├── README.md
├── requirements.txt
├── .gitignore
├── grafik.gnuplot
│
├── simulasi_kipas_rk4.py
├── dashboard.py
│
├── matlab/
│   ├── validasi_rotor_kipas.m
│   └── validasi_getaran_rotor.m
│
├── data/
│   ├── data_rotasi.csv
│   ├── data_getaran.csv
│   ├── hasil_konvergensi.csv
│   └── hasil_eksperimen_parameter.csv
│
├── figures/
│   ├── FIGURE_1_rotational_dynamics.png
│   ├── FIGURE_2_rotor_vibration.png
│   ├── FIGURE_3_rotor_orbit.png
│   ├── FIGURE_4_parameter_sensitivity.png
│   ├── FIGURE_5_cross_platform_validation.png
│   └── FIGURE_6_validation_errors.png
│
├── results/
│   ├── validasi_python_matlab.csv
│   └── validasi_getaran_python_matlab.csv
│
└── paper/
    ├── main.tex
    └── paper_dinamika_rotor.pdf
```

### Keterangan File

| File | Fungsi |
|---|---|
| `simulasi_kipas_rk4.py` | Program utama simulasi dinamika rotasi dan getaran rotor menggunakan RK4 |
| `dashboard.py` | Program dashboard visualisasi menggunakan Streamlit |
| `requirements.txt` | Daftar pustaka Python yang diperlukan |
| `grafik.gnuplot` | Skrip pembuatan grafik menggunakan GNUplot |
| `data_rotasi.csv` | Data hasil simulasi dinamika rotasi |
| `data_getaran.csv` | Data hasil simulasi getaran rotor |
| `hasil_konvergensi.csv` | Data pengujian konvergensi metode RK4 |
| `hasil_eksperimen_parameter.csv` | Data eksperimen numerik variasi parameter |
| `validasi_rotor_kipas.m` | Program validasi model rotasi menggunakan MATLAB |
| `validasi_getaran_rotor.m` | Program validasi model getaran menggunakan MATLAB |
| `validasi_python_matlab.csv` | Data validasi rotasi Python dan MATLAB |
| `validasi_getaran_python_matlab.csv` | Data validasi getaran Python dan MATLAB |
| `main.tex` | Sumber dokumen penelitian dalam LaTeX |
| `paper_dinamika_rotor.pdf` | Dokumen penelitian dalam format PDF |

## 7. Instalasi dan Cara Menjalankan

Pastikan Python sudah terinstal pada komputer.

### 7.1 Instalasi Pustaka

Buka terminal pada direktori repository, kemudian jalankan:

```bash
pip install -r requirements.txt
```

### 7.2 Menjalankan Program Simulasi

Jalankan program utama:

```bash
python simulasi_kipas_rk4.py
```

Program menjalankan perhitungan dinamika rotasi dan getaran rotor sesuai implementasi yang tersedia.

### 7.3 Menjalankan Dashboard

Jalankan dashboard Streamlit:

```bash
streamlit run dashboard.py
```

Setelah perintah dijalankan, buka alamat lokal yang ditampilkan pada terminal untuk melihat dashboard hasil simulasi.

### 7.4 Menjalankan Validasi MATLAB

Buka MATLAB dan arahkan direktori kerja ke folder `matlab`.

Jalankan validasi dinamika rotasi:

```matlab
validasi_rotor_kipas
```

Jalankan validasi getaran rotor:

```matlab
validasi_getaran_rotor
```

### 7.5 Menghasilkan Grafik Menggunakan GNUplot

Pastikan GNUplot telah terinstal dan file `grafik.gnuplot` tersedia.

Jalankan perintah:

```bash
gnuplot grafik.gnuplot
```

Pastikan lokasi file CSV yang dibaca oleh skrip GNUplot sesuai dengan struktur direktori repository.

## 8. Teknologi yang Digunakan

| Teknologi | Fungsi |
|---|---|
| Python | Pemodelan dan simulasi numerik |
| NumPy | Operasi numerik dan perhitungan matematis |
| Pandas | Pengolahan dan penyimpanan data |
| Matplotlib | Pendukung visualisasi komputasi |
| Streamlit | Dashboard visualisasi hasil simulasi |
| MATLAB | Validasi silang hasil komputasi |
| GNUplot | Pembuatan grafik hasil simulasi |
| Arduino Uno | Platform integrasi instrumentasi |
| MPU6050 | Pembacaan percepatan tiga sumbu |
| Rotary Encoder KY-040 | Pembacaan pulsa putaran rotor |
| Wokwi | Simulasi rangkaian dan instrumentasi |

## 9. Integrasi Instrumentasi

Integrasi instrumentasi dikembangkan menggunakan Arduino Uno, sensor MPU6050, dan rotary encoder KY-040.

Komponen yang digunakan:

- **Arduino Uno:** Platform pembacaan dan pengolahan data sensor.
- **MPU6050:** Memperoleh data percepatan pada sumbu X, Y, dan Z.
- **Rotary Encoder KY-040:** Membaca pulsa putaran rotor untuk memperkirakan kecepatan rotasi.
- **Wokwi:** Lingkungan simulasi rangkaian dan instrumentasi.

Berdasarkan pengujian encoder pada konfigurasi yang digunakan, diperoleh 105 pulsa untuk lima putaran.

Perhitungan pulsa per putaran:

$$
PPR = \frac{105}{5} = 21
$$

Nilai 21 pulsa per putaran berlaku pada konfigurasi dan metode pembacaan encoder yang diuji.

Data instrumentasi digunakan untuk mendukung pembahasan mengenai akuisisi data dan pengukuran dinamika rotor.

**Batasan instrumentasi:**

1. Pengujian instrumentasi dilakukan menggunakan simulasi Wokwi.
2. Data percepatan MPU6050 tidak sama dengan pengukuran perpindahan rotor secara langsung.
3. Data sensor virtual tidak dapat dianggap sebagai hasil pengukuran fisik kipas angin.
4. Dashboard Streamlit berfungsi sebagai media visualisasi hasil komputasi, bukan sistem pemantauan fisik secara langsung dan real-time.

## 10. Batasan Penelitian

Penelitian ini memiliki beberapa batasan:

1. Parameter model rotasi dan model getaran berasal dari sumber penelitian yang berbeda.
2. Parameter model getaran mengacu pada sistem rotor-bearing dan bukan hasil identifikasi langsung pada kipas angin yang dimodelkan.
3. Validasi Python dan MATLAB menunjukkan konsistensi komputasi, bukan validasi eksperimental.
4. Integrasi instrumentasi dilakukan melalui simulasi Wokwi.
5. MPU6050 menghasilkan data percepatan, bukan pengukuran perpindahan rotor secara langsung.
6. Pengujian eksperimental menggunakan kipas angin fisik masih diperlukan untuk mengevaluasi kesesuaian model terhadap kondisi nyata.

## 11. Referensi Utama

1. Chen et al. (2026), *Cascaded MRAC-Feedforward Composite Control Strategy for Negative Pressure Stabilization of an Electric-Driven Seeding Fan*, **Agriculture**, 16(21), 2302.  
   DOI: https://doi.org/10.3390/agriculture16212302

2. Ogushi et al. (2014), *Experimental Study on Vibration and Noise Characteristics of Small Fan Motors*, **Transactions of the JSME**, 80(820), DR0383.  
   DOI: https://doi.org/10.1299/transjsme.2014dr0383

3. Park et al. (2017), *Comparative Performance Analysis of an Electric Motor Cooling Fan with Various Inlet Vent and Blade Shapes*, **International Journal of Fluid Machinery and Systems**, 10(4), 394–403.  
   DOI: https://doi.org/10.5293/IJFMS.2017.10.4.394

4. Quiroz-Bautista et al. (2025), *Experimental Implementation of Algebraic Identifier for Unbalance Parameters in a Rotor-Bearing System*, **Frontiers in Mechanical Engineering**, 11.  
   DOI: https://doi.org/10.3389/fmech.2025.1553759

---

**Catatan:** Parameter simulasi diambil dari sumber penelitian yang berbeda dan digunakan sebagai parameter acuan komputasi. Validasi eksperimental langsung pada kipas angin fisik masih diperlukan.
