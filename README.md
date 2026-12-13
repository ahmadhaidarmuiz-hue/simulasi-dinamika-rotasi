
# Pemodelan Dinamika Rotor Kipas Angin Menggunakan Metode RK4

## Informasi Proyek

**Judul:** Pemodelan Komprehensif dan Analisis Numerik Dinamika Rotor Kipas Angin: Perlambatan Rotasi, Getaran Akibat Ketidakseimbangan Massa, dan Simulasi Menggunakan Metode Runge-Kutta Orde Empat.

**Penulis:**
- Ahmad Haidar Muiz (2042261102)
- Devi Putra Setiawan (2042261107)

**Program Studi:** Teknologi Rekayasa Instrumentasi  
**Fakultas:** Vokasi  
**Institusi:** Institut Teknologi Sepuluh Nopember

## 1. Deskripsi Proyek

Proyek ini membahas pemodelan dinamika rotasi dan karakteristik getaran rotor pada sistem kipas angin menggunakan metode numerik Runge-Kutta orde empat (RK4).

Penelitian mencakup dua model utama:

1. **Dinamika Rotasi:** Menganalisis perlambatan kecepatan sudut rotor akibat torsi hambatan viskos dan aerodinamis setelah sumber daya motor diputus.
2. **Getaran Rotor:** Menganalisis respons getaran lateral akibat ketidakseimbangan massa menggunakan model Jeffcott rotor.

Simulasi dikembangkan menggunakan Python dan hasilnya divisualisasikan melalui dashboard Streamlit.

## 2. Metode yang Digunakan

- Pemodelan persamaan dinamika rotasi.
- Pemodelan getaran rotor Jeffcott dengan dua derajat kebebasan.
- Integrasi numerik Runge-Kutta orde empat (RK4).
- Verifikasi solusi numerik terhadap solusi analitik.
- Analisis konvergensi berdasarkan variasi langkah waktu.
- Eksperimen numerik variasi redaman viskos dan hambatan aerodinamis.

## 3. Parameter Simulasi

### Model Rotasi

| Parameter | Nilai |
|---|---:|
| Momen inersia | 1.2 × 10⁻⁴ kg m² |
| Redaman viskos | 1.0 × 10⁻⁴ N m s/rad |
| Koefisien aerodinamis | 7.68 × 10⁻⁷ N m s²/rad² |
| Kecepatan awal | 10500 RPM |

### Model Getaran

| Parameter | Nilai |
|---|---:|
| Massa efektif | 1.8581 kg |
| Redaman | 22.0293 N s/m |
| Kekakuan | 38804.7144 N/m |
| Ketidakseimbangan massa | 1.0752 × 10⁻⁴ kg m |
| Kecepatan sudut | 40π rad/s |

## 4. Hasil Simulasi

Hasil utama simulasi meliputi:

- Kecepatan sudut akhir rotor: 26.4573 rad/s.
- Perpindahan maksimum arah X: 0.237993 mm.
- Perpindahan maksimum arah Y: 0.232828 mm.
- Galat maksimum RK4 terhadap solusi analitik model rotasi: 1.0236 × 10⁻⁹ rad/s.

## 5. Struktur Repository

```text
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
```

## 6. Instalasi dan Cara Menjalankan

Pastikan Python sudah terinstal.

Instal seluruh pustaka yang dibutuhkan:

```bash
pip install -r requirements.txt
```

Jalankan program simulasi:

```bash
python simulasi_kipas_rk4.py
```

Jalankan dashboard:

```bash
streamlit run dashboard.py
```

## 7. Teknologi yang Digunakan

- Python
- NumPy
- Pandas
- Matplotlib
- Streamlit
- Arduino Uno
- MPU6050
- Rotary Encoder KY-040

## 8. Referensi Utama

1. Chen et al. (2026), *Agriculture*, DOI: 10.3390/agriculture16212302.
2. Ogushi et al. (2014), *Transactions of the JSME*, DOI: 10.1299/transjsme.2014dr0383.
3. Park et al. (2017), *International Journal of Fluid Machinery and Systems*, DOI: 10.5293/IJFMS.2017.10.4.394.
4. Quiroz-Bautista et al. (2025), *Frontiers in Mechanical Engineering*, DOI: 10.3389/fmech.2025.1553759.

---

**Catatan:** Parameter simulasi diambil dari sumber penelitian yang berbeda dan digunakan sebagai parameter acuan komputasi. Validasi eksperimental langsung pada kipas angin fisik masih diperlukan.
