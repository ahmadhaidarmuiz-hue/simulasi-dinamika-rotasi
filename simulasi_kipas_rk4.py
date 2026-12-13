
"""
SIMULASI DINAMIKA ROTASI DAN KARAKTERISTIK GETARAN ROTOR KIPAS
Metode Numerik: Runge-Kutta Orde 4 (RK4)

MODEL 1: Dinamika rotasi (coast-down)
MODEL 2: Getaran rotor Jeffcott akibat ketidakseimbangan

FITUR:
1. Simulasi dinamika rotasi
2. Simulasi getaran rotor
3. Verifikasi solusi analitik
4. Pemeriksaan konsistensi fisika
5. Pengujian konvergensi RK4
6. Eksperimen variasi parameter B dan kL
7. Lima grafik simulasi
8. Penyimpanan data CSV

Catatan:
Parameter rotasi dan getaran berasal dari dua penelitian
berbeda. Kedua model disimulasikan secara terpisah.
"""

import numpy as np
import matplotlib.pyplot as plt
import csv
from pathlib import Path


# ==========================================================
# 1. PARAMETER MODEL DINAMIKA ROTASI
# Chen et al. (2026)
# ==========================================================

J = 1.2e-4
B = 1.0e-4
kL = 7.68e-7

RPM_awal = 10500.0
omega_awal = RPM_awal * 2 * np.pi / 60

waktu_rotasi = 2.0
dt_rotasi = 0.0005


# ==========================================================
# 2. PARAMETER MODEL GETARAN ROTOR
# Quiroz-Bautista et al. (2025)
# ==========================================================

M = 1.8581
C = 22.0293
K = 38804.7144
U = 1.0752e-4

alpha = np.pi / 6
omega_getaran = 40 * np.pi

waktu_getaran = 1.5
dt_getaran = 0.0005


# ==========================================================
# 3. PARAMETER UJI KONVERGENSI
# ==========================================================

daftar_dt = [0.001, 0.0005, 0.00025]
dt_referensi = 0.0000625


# ==========================================================
# 4. FOLDER PENYIMPANAN
# ==========================================================

folder = Path("hasil_simulasi")
folder.mkdir(exist_ok=True)


# ==========================================================
# 5. FUNGSI RUNGE-KUTTA ORDE 4
# ==========================================================

def rk4_step(f, t, state, dt):

    k1 = f(t, state)
    k2 = f(t + dt / 2, state + dt * k1 / 2)
    k3 = f(t + dt / 2, state + dt * k2 / 2)
    k4 = f(t + dt, state + dt * k3)

    return state + (dt / 6) * (
        k1 + 2*k2 + 2*k3 + k4
    )


def integrasi_rk4(f, t_awal, t_akhir, dt, kondisi_awal):

    if dt <= 0:
        raise ValueError("dt harus lebih besar dari nol.")

    jumlah_langkah = round((t_akhir - t_awal) / dt)

    if not np.isclose(
        jumlah_langkah * dt,
        t_akhir - t_awal
    ):
        raise ValueError("Rentang waktu harus habis dibagi dt.")

    waktu = (
        t_awal + np.arange(jumlah_langkah + 1) * dt
    )

    state = np.zeros(
        (jumlah_langkah + 1, len(kondisi_awal))
    )

    state[0] = kondisi_awal

    for i in range(jumlah_langkah):

        state[i + 1] = rk4_step(
            f,
            waktu[i],
            state[i],
            dt
        )

    return waktu, state


# ==========================================================
# 6. MODEL DINAMIKA ROTASI
# State: [omega, theta]
# ==========================================================

def model_rotasi(t, state):

    omega, theta = state

    domega = (
        -(B / J) * omega
        -(kL / J) * omega**2
    )

    dtheta = omega

    return np.array([domega, dtheta])


# ==========================================================
# 7. SOLUSI ANALITIK MODEL ROTASI
# ==========================================================

def solusi_analitik(t):

    a = B / J
    c = kL / J

    eksponensial = np.exp(-a * t)

    omega = (
        omega_awal * eksponensial
        /
        (
            1 + (c * omega_awal / a)
            * (1 - eksponensial)
        )
    )

    return omega


# ==========================================================
# 8. MODEL GETARAN ROTOR JEFFCOTT
# State: [x, vx, y, vy]
# ==========================================================

def model_getaran(t, state):

    x, vx, y, vy = state

    theta = omega_getaran * t
    domega = 0.0

    Fx = U * (
        domega * np.sin(theta + alpha)
        + omega_getaran**2 * np.cos(theta + alpha)
    )

    Fy = U * (
        omega_getaran**2 * np.sin(theta + alpha)
        - domega * np.cos(theta + alpha)
    )

    ax = (Fx - C * vx - K * x) / M
    ay = (Fy - C * vy - K * y) / M

    return np.array([vx, ax, vy, ay])


# ==========================================================
# 9. SIMULASI DINAMIKA ROTASI
# ==========================================================

t_rot, hasil_rot = integrasi_rk4(
    model_rotasi,
    0,
    waktu_rotasi,
    dt_rotasi,
    [omega_awal, 0]
)

omega_RK4 = hasil_rot[:, 0]
theta_rot = hasil_rot[:, 1]

omega_analitik = solusi_analitik(t_rot)


# ==========================================================
# 10. SIMULASI GETARAN ROTOR
# ==========================================================

t_get, hasil_get = integrasi_rk4(
    model_getaran,
    0,
    waktu_getaran,
    dt_getaran,
    [0, 0, 0, 0]
)

x = hasil_get[:, 0]
vx = hasil_get[:, 1]
y = hasil_get[:, 2]
vy = hasil_get[:, 3]


# ==========================================================
# 11. VERIFIKASI MODEL ROTASI DAN GETARAN
# ==========================================================

galat_rotasi = np.abs(omega_RK4 - omega_analitik)
galat_maksimum = np.max(galat_rotasi)

frekuensi_alami = np.sqrt(K / M)
frekuensi_Hz = frekuensi_alami / (2 * np.pi)

rasio_redaman = C / (2 * np.sqrt(K * M))


# ==========================================================
# 12. PEMERIKSAAN KONSISTENSI FISIKA
# ==========================================================

kecepatan_monoton_turun = np.all(
    np.diff(omega_RK4) < 0
)

energi_rotasi = 0.5 * J * omega_RK4**2

energi_monoton_turun = np.all(
    np.diff(energi_rotasi) < 0
)

kecepatan_positif = np.all(
    omega_RK4 > 0
)

frekuensi_konsisten = np.isclose(
    frekuensi_Hz,
    23.0,
    rtol=1e-5
)

print("\n========================================")
print("   PEMERIKSAAN KONSISTENSI FISIKA")
print("========================================")

print(
    f"Kecepatan sudut terus menurun : "
    f"{kecepatan_monoton_turun}"
)

print(
    f"Energi kinetik terus menurun : "
    f"{energi_monoton_turun}"
)

print(
    f"Kecepatan sudut tetap positif : "
    f"{kecepatan_positif}"
)

print(
    f"Frekuensi alami konsisten    : "
    f"{frekuensi_konsisten}"
)


# ==========================================================
# 13. MENAMPILKAN HASIL SIMULASI
# ==========================================================

print("\n========================================")
print("       HASIL SIMULASI DINAMIKA ROTASI")
print("========================================")

print(f"Kecepatan awal        : {omega_RK4[0]:.9f} rad/s")
print(f"Kecepatan akhir       : {omega_RK4[-1]:.9f} rad/s")
print(f"Solusi analitik akhir : {omega_analitik[-1]:.9f} rad/s")
print(f"Galat maksimum        : {galat_maksimum:.9e} rad/s")

print("\n========================================")
print("       HASIL SIMULASI GETARAN ROTOR")
print("========================================")

print(f"Frekuensi alami       : {frekuensi_Hz:.6f} Hz")
print(f"Rasio redaman         : {rasio_redaman:.6f}")
print(f"Perpindahan maksimum X: {np.max(np.abs(x))*1000:.9f} mm")
print(f"Perpindahan maksimum Y: {np.max(np.abs(y))*1000:.9f} mm")


# ==========================================================
# 14. MENYIMPAN DATA ROTASI
# ==========================================================

with open(
    folder / "data_rotasi.csv",
    "w",
    newline=""
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "Waktu (s)",
        "Omega RK4 (rad/s)",
        "Omega Analitik (rad/s)",
        "Theta (rad)",
        "Energi Kinetik (J)"
    ])

    writer.writerows(zip(
        t_rot,
        omega_RK4,
        omega_analitik,
        theta_rot,
        energi_rotasi
    ))


# ==========================================================
# 15. MENYIMPAN DATA GETARAN
# ==========================================================

with open(
    folder / "data_getaran.csv",
    "w",
    newline=""
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "Waktu (s)",
        "X (m)",
        "Vx (m/s)",
        "Y (m)",
        "Vy (m/s)"
    ])

    writer.writerows(zip(t_get, x, vx, y, vy))


# ==========================================================
# 16. GRAFIK 1: KECEPATAN SUDUT ROTOR
# ==========================================================

plt.figure(figsize=(9, 5))

plt.plot(
    t_rot,
    omega_RK4,
    label="RK4",
    linewidth=2
)

plt.plot(
    t_rot,
    omega_analitik,
    "--",
    label="Solusi Analitik"
)

plt.xlabel("Waktu (s)")
plt.ylabel("Kecepatan Sudut (rad/s)")
plt.title("Coast-down Kecepatan Sudut Rotor")

plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig(
    folder / "grafik_1_rotasi.png",
    dpi=300
)


# ==========================================================
# 17. GRAFIK 2: RESPONS GETARAN
# ==========================================================

plt.figure(figsize=(9, 5))

plt.plot(
    t_get,
    x * 1000,
    label="Perpindahan X"
)

plt.plot(
    t_get,
    y * 1000,
    label="Perpindahan Y"
)

plt.xlabel("Waktu (s)")
plt.ylabel("Perpindahan (mm)")
plt.title("Respons Getaran Rotor")

plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig(
    folder / "grafik_2_getaran.png",
    dpi=300
)


# ==========================================================
# 18. GRAFIK 3: ORBIT ROTOR
# ==========================================================

plt.figure(figsize=(6, 6))

plt.plot(x * 1000, y * 1000)

plt.xlabel("Perpindahan X (mm)")
plt.ylabel("Perpindahan Y (mm)")
plt.title("Orbit Rotor pada Bidang X-Y")

plt.axis("equal")
plt.grid(True)
plt.tight_layout()

plt.savefig(
    folder / "grafik_3_orbit.png",
    dpi=300
)


# ==========================================================
# 19. SOLUSI REFERENSI ROTASI
# ==========================================================

t_ref_rot, rot_ref = integrasi_rk4(
    model_rotasi,
    0,
    waktu_rotasi,
    dt_referensi,
    [omega_awal, 0]
)

omega_ref = rot_ref[:, 0]


# ==========================================================
# 20. SOLUSI REFERENSI GETARAN
# ==========================================================

t_ref_get, get_ref = integrasi_rk4(
    model_getaran,
    0,
    waktu_getaran,
    dt_referensi,
    [0, 0, 0, 0]
)

x_ref = get_ref[:, 0]
y_ref = get_ref[:, 2]


# ==========================================================
# 21. UJI KONVERGENSI MODEL ROTASI
# ==========================================================

hasil_konvergensi_rotasi = []

for dt_uji in daftar_dt:

    t_uji, rot_uji = integrasi_rk4(
        model_rotasi,
        0,
        waktu_rotasi,
        dt_uji,
        [omega_awal, 0]
    )

    omega_uji = rot_uji[:, 0]

    faktor = round(dt_uji / dt_referensi)
    omega_ref_sampel = omega_ref[::faktor]

    galat_analitik = np.max(
        np.abs(omega_uji - solusi_analitik(t_uji))
    )

    galat_referensi = np.max(
        np.abs(omega_uji - omega_ref_sampel)
    )

    hasil_konvergensi_rotasi.append({
        "dt": dt_uji,
        "omega_akhir": omega_uji[-1],
        "galat_analitik": galat_analitik,
        "galat_referensi": galat_referensi
    })


# ==========================================================
# 22. UJI KONVERGENSI MODEL GETARAN
# ==========================================================

hasil_konvergensi_getaran = []

for dt_uji in daftar_dt:

    t_uji, get_uji = integrasi_rk4(
        model_getaran,
        0,
        waktu_getaran,
        dt_uji,
        [0, 0, 0, 0]
    )

    x_uji = get_uji[:, 0]
    y_uji = get_uji[:, 2]

    faktor = round(dt_uji / dt_referensi)

    x_ref_sampel = x_ref[::faktor]
    y_ref_sampel = y_ref[::faktor]

    galat_x = np.max(
        np.abs(x_uji - x_ref_sampel)
    ) * 1000

    galat_y = np.max(
        np.abs(y_uji - y_ref_sampel)
    ) * 1000

    galat_x_akhir = abs(
        x_uji[-1] - x_ref_sampel[-1]
    ) * 1000

    galat_y_akhir = abs(
        y_uji[-1] - y_ref_sampel[-1]
    ) * 1000

    hasil_konvergensi_getaran.append({
        "dt": dt_uji,
        "galat_x": galat_x,
        "galat_y": galat_y,
        "galat_x_akhir": galat_x_akhir,
        "galat_y_akhir": galat_y_akhir,
        "x_maks": np.max(np.abs(x_uji)) * 1000,
        "y_maks": np.max(np.abs(y_uji)) * 1000
    })


# ==========================================================
# 23. MENAMPILKAN HASIL KONVERGENSI ROTASI
# ==========================================================

print("\n========================================")
print("       KONVERGENSI MODEL ROTASI")
print("========================================")

print(
    "dt (s)       Omega akhir       "
    "Galat analitik       Galat referensi"
)

for data in hasil_konvergensi_rotasi:

    print(
        f"{data['dt']:.6f}    "
        f"{data['omega_akhir']:.9f}    "
        f"{data['galat_analitik']:.6e}    "
        f"{data['galat_referensi']:.6e}"
    )


# ==========================================================
# 24. MENAMPILKAN HASIL KONVERGENSI GETARAN
# ==========================================================

print("\n========================================")
print("       KONVERGENSI MODEL GETARAN")
print("========================================")

print(
    "dt (s)       Galat X (mm)       "
    "Galat Y (mm)       X akhir error       Y akhir error"
)

for data in hasil_konvergensi_getaran:

    print(
        f"{data['dt']:.6f}    "
        f"{data['galat_x']:.9e}    "
        f"{data['galat_y']:.9e}    "
        f"{data['galat_x_akhir']:.9e}    "
        f"{data['galat_y_akhir']:.9e}"
    )


# ==========================================================
# 25. ESTIMASI ORDE KONVERGENSI
# ==========================================================

print("\n========================================")
print("       ESTIMASI ORDE KONVERGENSI")
print("========================================")

for nama_galat in ["galat_x", "galat_y"]:

    print(f"\nArah {nama_galat[-1].upper()}:")

    for i in range(len(daftar_dt) - 1):

        error_kasar = hasil_konvergensi_getaran[i][nama_galat]
        error_halus = hasil_konvergensi_getaran[i + 1][nama_galat]

        if error_kasar > 0 and error_halus > 0:

            orde = np.log(
                error_kasar / error_halus
            ) / np.log(2)

            print(
                f"dt {daftar_dt[i]:.6f} ke "
                f"{daftar_dt[i+1]:.6f}: "
                f"orde teramati = {orde:.4f}"
            )


# ==========================================================
# 26. MENYIMPAN HASIL KONVERGENSI
# ==========================================================

with open(
    folder / "hasil_konvergensi.csv",
    "w",
    newline=""
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "Model",
        "dt (s)",
        "Omega akhir (rad/s)",
        "Galat analitik",
        "Galat referensi X (mm)",
        "Galat referensi Y (mm)",
        "Galat X akhir (mm)",
        "Galat Y akhir (mm)",
        "X maksimum (mm)",
        "Y maksimum (mm)"
    ])

    for data in hasil_konvergensi_rotasi:

        writer.writerow([
            "Rotasi",
            data["dt"],
            data["omega_akhir"],
            data["galat_analitik"],
            "", "", "", "", "", ""
        ])

    for data in hasil_konvergensi_getaran:

        writer.writerow([
            "Getaran",
            data["dt"],
            "",
            "",
            data["galat_x"],
            data["galat_y"],
            data["galat_x_akhir"],
            data["galat_y_akhir"],
            data["x_maks"],
            data["y_maks"]
        ])


# ==========================================================
# 27. EKSPERIMEN NUMERIK VARIASI PARAMETER
# ==========================================================

def model_rotasi_variasi(t, state, B_uji, kL_uji):

    omega, theta = state

    domega = (
        -(B_uji / J) * omega
        -(kL_uji / J) * omega**2
    )

    dtheta = omega

    return np.array([domega, dtheta])


# ==========================================================
# 28. EKSPERIMEN 1: VARIASI REDAMAN VISKOS (B)
# ==========================================================

variasi_B = [
    0.5 * B,
    B,
    1.5 * B
]

hasil_B = []

plt.figure(figsize=(9, 5))

for B_uji in variasi_B:

    t_uji, hasil_uji = integrasi_rk4(
        lambda t, state: model_rotasi_variasi(
            t, state, B_uji, kL
        ),
        0,
        waktu_rotasi,
        dt_rotasi,
        [omega_awal, 0]
    )

    omega_uji = hasil_uji[:, 0]
    hasil_B.append(omega_uji)

    plt.plot(
        t_uji,
        omega_uji,
        label=f"B = {B_uji:.2e}"
    )

plt.xlabel("Waktu (s)")
plt.ylabel("Kecepatan Sudut (rad/s)")
plt.title("Pengaruh Variasi Redaman Viskos terhadap Kecepatan Rotor")

plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig(
    folder / "grafik_4_variasi_redaman.png",
    dpi=300
)


# ==========================================================
# 29. EKSPERIMEN 2: VARIASI HAMBATAN AERODINAMIS (kL)
# ==========================================================

variasi_kL = [
    0.5 * kL,
    kL,
    1.5 * kL
]

hasil_kL = []

plt.figure(figsize=(9, 5))

for kL_uji in variasi_kL:

    t_uji, hasil_uji = integrasi_rk4(
        lambda t, state: model_rotasi_variasi(
            t, state, B, kL_uji
        ),
        0,
        waktu_rotasi,
        dt_rotasi,
        [omega_awal, 0]
    )

    omega_uji = hasil_uji[:, 0]
    hasil_kL.append(omega_uji)

    plt.plot(
        t_uji,
        omega_uji,
        label=f"kL = {kL_uji:.2e}"
    )

plt.xlabel("Waktu (s)")
plt.ylabel("Kecepatan Sudut (rad/s)")
plt.title("Pengaruh Variasi Hambatan Aerodinamis terhadap Kecepatan Rotor")

plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig(
    folder / "grafik_5_variasi_aerodinamis.png",
    dpi=300
)


# ==========================================================
# 30. MENYIMPAN DATA EKSPERIMEN PARAMETER
# ==========================================================

with open(
    folder / "hasil_eksperimen_parameter.csv",
    "w",
    newline=""
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "Waktu (s)",
        "Omega B Rendah (rad/s)",
        "Omega B Acuan (rad/s)",
        "Omega B Tinggi (rad/s)",
        "Omega kL Rendah (rad/s)",
        "Omega kL Acuan (rad/s)",
        "Omega kL Tinggi (rad/s)"
    ])

    writer.writerows(zip(
        t_rot,
        hasil_B[0],
        hasil_B[1],
        hasil_B[2],
        hasil_kL[0],
        hasil_kL[1],
        hasil_kL[2]
    ))


# ==========================================================
# 31. MENAMPILKAN HASIL EKSPERIMEN PARAMETER
# ==========================================================

print("\n========================================")
print("       EKSPERIMEN VARIASI PARAMETER")
print("========================================")

print("\nPengaruh koefisien redaman viskos (B):")

for i, B_uji in enumerate(variasi_B):

    print(
        f"B = {B_uji:.2e} | "
        f"Omega akhir = {hasil_B[i][-1]:.9f} rad/s"
    )

print("\nPengaruh hambatan aerodinamis (kL):")

for i, kL_uji in enumerate(variasi_kL):

    print(
        f"kL = {kL_uji:.2e} | "
        f"Omega akhir = {hasil_kL[i][-1]:.9f} rad/s"
    )


# ==========================================================
# 32. MENAMPILKAN GRAFIK
# ==========================================================

plt.show()


# ==========================================================
# 33. INFORMASI AKHIR
# ==========================================================

print("\n========================================")
print("           SIMULASI SELESAI")
print("========================================")

print(f"Folder hasil: {folder.resolve()}")

print("\nFile yang dihasilkan:")
print("1. data_rotasi.csv")
print("2. data_getaran.csv")
print("3. hasil_konvergensi.csv")
print("4. hasil_eksperimen_parameter.csv")
print("5. grafik_1_rotasi.png")
print("6. grafik_2_getaran.png")
print("7. grafik_3_orbit.png")
print("8. grafik_4_variasi_redaman.png")
print("9. grafik_5_variasi_aerodinamis.png")

print("\nSemua hasil berhasil disimpan.")
print("========================================")
