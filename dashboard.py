
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt


# ============================================================
# 1. KONFIGURASI DASHBOARD
# ============================================================

st.set_page_config(
    page_title="Rotor Dynamics & Vibration Monitoring",
    page_icon="⚙️",
    layout="wide",
)

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "hasil_simulasi"

FILES = {
    "rotasi": DATA_DIR / "data_rotasi.csv",
    "getaran": DATA_DIR / "data_getaran.csv",
    "eksperimen": DATA_DIR / "hasil_eksperimen_parameter.csv",
    "konvergensi": DATA_DIR / "hasil_konvergensi.csv",
}


# ============================================================
# 2. FUNGSI PEMBACAAN DATA
# ============================================================

@st.cache_data
def load_csv(path):
    if not path.exists():
        return None
    return pd.read_csv(path)


rotasi = load_csv(FILES["rotasi"])
getaran = load_csv(FILES["getaran"])
eksperimen = load_csv(FILES["eksperimen"])
konvergensi = load_csv(FILES["konvergensi"])


# ============================================================
# 3. HEADER
# ============================================================

st.title("⚙️ Rotor Dynamics & Vibration Monitoring System")

st.caption(
    "Simulasi dinamika rotasi dan karakteristik getaran rotor "
    "menggunakan metode Runge-Kutta orde 4 (RK4)."
)

st.info(
    "Dashboard ini menyajikan hasil komputasi model matematis "
    "berdasarkan parameter literatur. Data bukan hasil pengukuran "
    "langsung dari kipas angin fisik."
)


# ============================================================
# 4. PEMERIKSAAN DATA
# ============================================================

missing = []

for name, data in [
    ("data_rotasi.csv", rotasi),
    ("data_getaran.csv", getaran),
]:
    if data is None:
        missing.append(name)

if missing:
    st.error(
        "File data utama tidak ditemukan: "
        + ", ".join(missing)
        + ". Pastikan semua file berada di folder hasil_simulasi."
    )
    st.stop()


rotasi = rotasi.copy()
getaran = getaran.copy()

required_rot = [
    "Waktu (s)",
    "Omega RK4 (rad/s)",
    "Omega Analitik (rad/s)",
]

required_vib = [
    "Waktu (s)",
    "X (m)",
    "Y (m)",
]

if not all(c in rotasi.columns for c in required_rot):
    st.error("Struktur kolom data_rotasi.csv tidak sesuai.")
    st.stop()

if not all(c in getaran.columns for c in required_vib):
    st.error("Struktur kolom data_getaran.csv tidak sesuai.")
    st.stop()


# Konversi meter menjadi milimeter.
getaran["X (mm)"] = getaran["X (m)"] * 1000.0
getaran["Y (mm)"] = getaran["Y (m)"] * 1000.0


# ============================================================
# 5. PERHITUNGAN RINGKASAN
# ============================================================

omega_awal = rotasi["Omega RK4 (rad/s)"].iloc[0]
omega_akhir = rotasi["Omega RK4 (rad/s)"].iloc[-1]

x_max = getaran["X (mm)"].abs().max()
y_max = getaran["Y (mm)"].abs().max()

durasi_rot = rotasi["Waktu (s)"].iloc[-1]
durasi_get = getaran["Waktu (s)"].iloc[-1]

galat_rotasi = (
    rotasi["Omega RK4 (rad/s)"]
    - rotasi["Omega Analitik (rad/s)"]
).abs().max()


# ============================================================
# 6. METRIK UTAMA
# ============================================================

st.subheader("Ringkasan Hasil Simulasi")

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric(
    "Kecepatan Sudut Awal",
    f"{omega_awal:,.2f} rad/s"
)

c2.metric(
    "Kecepatan Sudut Akhir",
    f"{omega_akhir:,.2f} rad/s"
)

c3.metric(
    "Durasi Rotasi",
    f"{durasi_rot:.2f} s"
)

c4.metric(
    "Perpindahan Maksimum X",
    f"{x_max:.4f} mm"
)

c5.metric(
    "Perpindahan Maksimum Y",
    f"{y_max:.4f} mm"
)


st.divider()


# ============================================================
# 7. NAVIGASI
# ============================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Ikhtisar",
    "Dinamika Rotasi",
    "Getaran Rotor",
    "Variasi Parameter",
    "Konvergensi RK4",
])


# ============================================================
# TAB 1 - IKHTISAR
# ============================================================

with tab1:

    st.subheader("Ikhtisar Perilaku Rotor")

    left, right = st.columns(2)

    with left:

        fig, ax = plt.subplots(figsize=(7, 4))

        ax.plot(
            rotasi["Waktu (s)"],
            rotasi["Omega RK4 (rad/s)"],
            label="RK4",
            linewidth=1.8,
        )

        ax.plot(
            rotasi["Waktu (s)"],
            rotasi["Omega Analitik (rad/s)"],
            "--",
            label="Analitik",
            linewidth=1.2,
        )

        ax.set_xlabel("Waktu (s)")
        ax.set_ylabel("Kecepatan Sudut (rad/s)")
        ax.set_title("Penurunan Kecepatan Sudut")
        ax.grid(True, alpha=0.3)
        ax.legend()

        st.pyplot(fig)
        plt.close(fig)

    with right:

        fig, ax = plt.subplots(figsize=(7, 4))

        ax.plot(
            getaran["X (mm)"],
            getaran["Y (mm)"],
            linewidth=1.2,
        )

        ax.set_xlabel("Perpindahan X (mm)")
        ax.set_ylabel("Perpindahan Y (mm)")
        ax.set_title("Orbit Pusat Rotor")
        ax.grid(True, alpha=0.3)
        ax.axis("equal")

        st.pyplot(fig)
        plt.close(fig)

    st.markdown(
        """
        **Interpretasi**

        Model rotasi memperlihatkan penurunan kecepatan sudut
        akibat torsi redaman dan beban aerodinamis.

        Model getaran memperlihatkan respons perpindahan rotor
        pada arah X dan Y akibat eksitasi ketidakseimbangan.
        """
    )


# ============================================================
# TAB 2 - DINAMIKA ROTASI
# ============================================================

with tab2:

    st.subheader("Dinamika Rotasi: Coast-Down")

    fig, ax = plt.subplots(figsize=(10, 4.5))

    ax.plot(
        rotasi["Waktu (s)"],
        rotasi["Omega RK4 (rad/s)"],
        label="RK4",
        linewidth=2,
    )

    ax.plot(
        rotasi["Waktu (s)"],
        rotasi["Omega Analitik (rad/s)"],
        "--",
        label="Solusi Analitik",
    )

    ax.set_xlabel("Waktu (s)")
    ax.set_ylabel("Kecepatan Sudut (rad/s)")
    ax.set_title("Perbandingan Solusi RK4 dan Analitik")
    ax.grid(True, alpha=0.3)
    ax.legend()

    st.pyplot(fig)
    plt.close(fig)

    a, b = st.columns(2)

    a.metric(
        "Galat Absolut Maksimum",
        f"{galat_rotasi:.6e} rad/s",
    )

    b.metric(
        "Kecepatan Sudut Akhir",
        f"{omega_akhir:.6f} rad/s",
    )

    st.markdown(
        """
        **Interpretasi**

        Kurva RK4 dan solusi analitik menunjukkan kesesuaian
        yang sangat tinggi. Galat numerik yang kecil menunjukkan
        bahwa metode RK4 mampu menyelesaikan persamaan dinamika
        rotasi dengan akurasi yang baik pada ukuran langkah
        waktu yang digunakan.
        """
    )

    st.download_button(
        "Unduh Data Rotasi CSV",
        data=rotasi.to_csv(index=False).encode("utf-8-sig"),
        file_name="data_rotasi_dashboard.csv",
        mime="text/csv",
    )


# ============================================================
# TAB 3 - GETARAN ROTOR
# ============================================================

with tab3:

    st.subheader("Karakteristik Getaran Rotor")

    fig, ax = plt.subplots(figsize=(10, 4.5))

    ax.plot(
        getaran["Waktu (s)"],
        getaran["X (mm)"],
        label="Perpindahan X",
        linewidth=1.4,
    )

    ax.plot(
        getaran["Waktu (s)"],
        getaran["Y (mm)"],
        label="Perpindahan Y",
        linewidth=1.4,
    )

    ax.set_xlabel("Waktu (s)")
    ax.set_ylabel("Perpindahan (mm)")
    ax.set_title("Respons Perpindahan Rotor terhadap Waktu")
    ax.grid(True, alpha=0.3)
    ax.legend()

    st.pyplot(fig)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.plot(
        getaran["X (mm)"],
        getaran["Y (mm)"],
        linewidth=1.2,
    )

    ax.set_xlabel("Perpindahan X (mm)")
    ax.set_ylabel("Perpindahan Y (mm)")
    ax.set_title("Orbit Pusat Rotor pada Bidang X-Y")
    ax.grid(True, alpha=0.3)
    ax.axis("equal")

    st.pyplot(fig)
    plt.close(fig)

    c1, c2 = st.columns(2)

    c1.metric(
        "Perpindahan Maksimum X",
        f"{x_max:.6f} mm",
    )

    c2.metric(
        "Perpindahan Maksimum Y",
        f"{y_max:.6f} mm",
    )

    st.markdown(
        """
        **Interpretasi**

        Respons perpindahan pada arah X dan Y menunjukkan
        getaran akibat gaya eksitasi ketidakseimbangan rotor.

        Bentuk orbit menggambarkan lintasan pusat rotor
        pada bidang lateral selama proses simulasi.
        """
    )

    st.caption(
        "Perpindahan berasal dari hasil komputasi model Jeffcott "
        "rotor, bukan pembacaan sensor MPU6050 fisik."
    )

    st.download_button(
        "Unduh Data Getaran CSV",
        data=getaran.to_csv(index=False).encode("utf-8-sig"),
        file_name="data_getaran_dashboard.csv",
        mime="text/csv",
    )


# ============================================================
# TAB 4 - VARIASI PARAMETER
# ============================================================

with tab4:

    st.subheader("Eksperimen Numerik Variasi Parameter")

    if eksperimen is None:

        st.warning(
            "File hasil_eksperimen_parameter.csv tidak ditemukan."
        )

    else:

        time_col = "Waktu (s)"

        b_cols = [
            "Omega B Rendah (rad/s)",
            "Omega B Acuan (rad/s)",
            "Omega B Tinggi (rad/s)",
        ]

        kl_cols = [
            "Omega kL Rendah (rad/s)",
            "Omega kL Acuan (rad/s)",
            "Omega kL Tinggi (rad/s)",
        ]

        # ----------------------------------------------------
        # VARIASI REDAMAN
        # ----------------------------------------------------

        st.markdown("### A. Pengaruh Koefisien Redaman B")

        if all(c in eksperimen.columns for c in [time_col] + b_cols):

            fig, ax = plt.subplots(figsize=(10, 4.5))

            for col, label in zip(
                b_cols,
                ["B Rendah", "B Acuan", "B Tinggi"],
            ):

                ax.plot(
                    eksperimen[time_col],
                    eksperimen[col],
                    label=label,
                    linewidth=1.8,
                )

            ax.set_xlabel("Waktu (s)")
            ax.set_ylabel("Kecepatan Sudut (rad/s)")
            ax.set_title("Pengaruh Variasi Koefisien Redaman B")
            ax.grid(True, alpha=0.3)
            ax.legend()

            st.pyplot(fig)
            plt.close(fig)

            st.markdown(
                """
                **Interpretasi**

                Peningkatan koefisien redaman B menyebabkan
                penurunan kecepatan sudut rotor berlangsung
                lebih cepat. Redaman yang lebih besar menghasilkan
                torsi hambat yang lebih besar pada kecepatan sudut
                yang sama.
                """
            )

        else:

            st.warning("Kolom variasi B tidak lengkap.")

        st.divider()

        # ----------------------------------------------------
        # VARIASI AERODINAMIS
        # ----------------------------------------------------

        st.markdown("### B. Pengaruh Koefisien Aerodinamis kL")

        if all(c in eksperimen.columns for c in [time_col] + kl_cols):

            fig, ax = plt.subplots(figsize=(10, 4.5))

            for col, label in zip(
                kl_cols,
                ["kL Rendah", "kL Acuan", "kL Tinggi"],
            ):

                ax.plot(
                    eksperimen[time_col],
                    eksperimen[col],
                    label=label,
                    linewidth=1.8,
                )

            ax.set_xlabel("Waktu (s)")
            ax.set_ylabel("Kecepatan Sudut (rad/s)")
            ax.set_title("Pengaruh Variasi Koefisien Aerodinamis kL")
            ax.grid(True, alpha=0.3)
            ax.legend()

            st.pyplot(fig)
            plt.close(fig)

            st.markdown(
                """
                **Interpretasi**

                Peningkatan koefisien aerodinamis kL menyebabkan
                penurunan kecepatan sudut yang lebih cepat karena
                torsi hambat aerodinamis meningkat seiring
                bertambahnya kecepatan sudut.
                """
            )

        else:

            st.warning("Kolom variasi kL tidak lengkap.")

        st.download_button(
            "Unduh Data Variasi Parameter CSV",
            data=eksperimen.to_csv(index=False).encode("utf-8-sig"),
            file_name="hasil_eksperimen_parameter_dashboard.csv",
            mime="text/csv",
        )

        st.caption(
            "Variasi parameter merupakan eksperimen numerik "
            "dengan skenario nilai yang ditentukan dalam model, "
            "bukan rentang hasil pengukuran kipas fisik."
        )


# ============================================================
# TAB 5 - KONVERGENSI RK4
# ============================================================

with tab5:

    st.subheader("Uji Konvergensi Numerik RK4")

    if konvergensi is None:

        st.warning("File hasil_konvergensi.csv tidak ditemukan.")

    else:

        df = konvergensi.copy()

        # Pastikan ukuran langkah waktu numerik.
        if "dt (s)" not in df.columns:

            st.error("Kolom dt (s) tidak ditemukan.")

        elif "Model" not in df.columns:

            st.error("Kolom Model tidak ditemukan.")

        else:

            df["dt (s)"] = pd.to_numeric(
                df["dt (s)"],
                errors="coerce",
            )

            rot_df = df[
                df["Model"].astype(str).str.lower() == "rotasi"
            ].copy()

            vib_df = df[
                df["Model"].astype(str).str.lower() == "getaran"
            ].copy()

            rot_df = rot_df.sort_values(
                "dt (s)",
                ascending=False,
            )

            vib_df = vib_df.sort_values(
                "dt (s)",
                ascending=False,
            )

            # ------------------------------------------------
            # A. KONVERGENSI ROTASI
            # ------------------------------------------------

            st.markdown("### A. Konvergensi Model Rotasi")

            rot_cols = [
                c for c in [
                    "dt (s)",
                    "Omega akhir (rad/s)",
                    "Galat maksimum (rad/s)",
                    "Galat analitik",
                ]
                if c in rot_df.columns
            ]

            if not rot_df.empty:

                rot_display = rot_df[rot_cols].copy()

                st.dataframe(
                    rot_display,
                    use_container_width=True,
                    hide_index=True,
                )

                error_col = next(
                    (
                        c for c in [
                            "Galat maksimum (rad/s)",
                            "Galat analitik",
                        ]
                        if c in rot_df.columns
                    ),
                    None,
                )

                if error_col is not None:

                    plot_rot = rot_df.dropna(
                        subset=["dt (s)", error_col]
                    )

                    plot_rot = plot_rot[
                        (plot_rot["dt (s)"] > 0)
                        & (plot_rot[error_col] > 0)
                    ]

                    if not plot_rot.empty:

                        fig, ax = plt.subplots(figsize=(8, 4.5))

                        ax.loglog(
                            plot_rot["dt (s)"],
                            plot_rot[error_col],
                            marker="o",
                            linewidth=2,
                            label="Galat terhadap solusi analitik",
                        )

                        ax.set_xlabel("Ukuran Langkah Waktu dt (s)")
                        ax.set_ylabel("Galat Maksimum (rad/s)")
                        ax.set_title(
                            "Konvergensi Numerik Model Rotasi"
                        )

                        ax.grid(
                            True,
                            which="both",
                            alpha=0.3,
                        )

                        ax.legend()

                        st.pyplot(fig)
                        plt.close(fig)

                st.markdown(
                    """
                    **Interpretasi**

                    Pengecilan ukuran langkah waktu menyebabkan
                    galat numerik model rotasi semakin kecil.
                    Hal ini menunjukkan konvergensi hasil RK4
                    terhadap solusi analitik.
                    """
                )

            else:

                st.warning("Data konvergensi rotasi tidak ditemukan.")

            st.divider()

            # ------------------------------------------------
            # B. KONVERGENSI GETARAN
            # ------------------------------------------------

            st.markdown("### B. Konvergensi Model Getaran")

            vibration_cols = [
                c for c in [
                    "dt (s)",
                    "X akhir (mm)",
                    "Y akhir (mm)",
                    "X maksimum (mm)",
                    "Y maksimum (mm)",
                    "Galat referensi X (mm)",
                    "Galat referensi Y (mm)",
                    "Galat X akhir (mm)",
                    "Galat Y akhir (mm)",
                ]
                if c in vib_df.columns
            ]

            if not vib_df.empty:

                st.dataframe(
                    vib_df[vibration_cols],
                    use_container_width=True,
                    hide_index=True,
                )

                # Jika kolom galat referensi tersedia,
                # gunakan kolom tersebut secara langsung.
                x_error_col = next(
                    (
                        c for c in [
                            "Galat referensi X (mm)",
                            "Galat X akhir (mm)",
                        ]
                        if c in vib_df.columns
                    ),
                    None,
                )

                y_error_col = next(
                    (
                        c for c in [
                            "Galat referensi Y (mm)",
                            "Galat Y akhir (mm)",
                        ]
                        if c in vib_df.columns
                    ),
                    None,
                )

                # Jika belum tersedia, hitung selisih
                # terhadap hasil dengan dt terkecil.
                if (
                    x_error_col is None
                    and "X akhir (mm)" in vib_df.columns
                ):

                    ref_x = vib_df.loc[
                        vib_df["dt (s)"].idxmin(),
                        "X akhir (mm)",
                    ]

                    vib_df["Selisih X terhadap dt terkecil (mm)"] = (
                        vib_df["X akhir (mm)"] - ref_x
                    ).abs()

                    x_error_col = (
                        "Selisih X terhadap dt terkecil (mm)"
                    )

                if (
                    y_error_col is None
                    and "Y akhir (mm)" in vib_df.columns
                ):

                    ref_y = vib_df.loc[
                        vib_df["dt (s)"].idxmin(),
                        "Y akhir (mm)",
                    ]

                    vib_df["Selisih Y terhadap dt terkecil (mm)"] = (
                        vib_df["Y akhir (mm)"] - ref_y
                    ).abs()

                    y_error_col = (
                        "Selisih Y terhadap dt terkecil (mm)"
                    )

                fig, ax = plt.subplots(figsize=(8, 4.5))

                plotted = False

                if x_error_col is not None:

                    px = vib_df.dropna(
                        subset=["dt (s)", x_error_col]
                    )

                    px = px[
                        (px["dt (s)"] > 0)
                        & (px[x_error_col] > 0)
                    ]

                    if not px.empty:

                        ax.loglog(
                            px["dt (s)"],
                            px[x_error_col],
                            marker="o",
                            linewidth=2,
                            label="Arah X",
                        )

                        plotted = True

                if y_error_col is not None:

                    py = vib_df.dropna(
                        subset=["dt (s)", y_error_col]
                    )

                    py = py[
                        (py["dt (s)"] > 0)
                        & (py[y_error_col] > 0)
                    ]

                    if not py.empty:

                        ax.loglog(
                            py["dt (s)"],
                            py[y_error_col],
                            marker="s",
                            linewidth=2,
                            label="Arah Y",
                        )

                        plotted = True

                if plotted:

                    ax.set_xlabel("Ukuran Langkah Waktu dt (s)")
                    ax.set_ylabel("Galat atau Selisih (mm)")
                    ax.set_title(
                        "Konvergensi Numerik Model Getaran"
                    )

                    ax.grid(
                        True,
                        which="both",
                        alpha=0.3,
                    )

                    ax.legend()

                    st.pyplot(fig)

                plt.close(fig)

                if (
                    "Selisih X terhadap dt terkecil (mm)" in vib_df.columns
                    or "Selisih Y terhadap dt terkecil (mm)" in vib_df.columns
                ):

                    st.caption(
                        "Grafik menunjukkan selisih hasil terhadap "
                        "simulasi dengan dt terkecil. Nilai ini bukan "
                        "galat terhadap solusi eksak."
                    )

                else:

                    st.caption(
                        "Grafik menggunakan nilai galat referensi "
                        "yang tersedia pada file hasil simulasi."
                    )

                st.markdown(
                    """
                    **Interpretasi**

                    Perubahan ukuran langkah waktu digunakan untuk
                    mengevaluasi kestabilan hasil numerik model getaran.
                    Semakin kecil selisih terhadap hasil referensi,
                    semakin konsisten hasil simulasi pada ukuran
                    langkah waktu yang diuji.
                    """
                )

            else:

                st.warning("Data konvergensi getaran tidak ditemukan.")

        # ----------------------------------------------------
        # UNDUH DATA KONVERGENSI
        # ----------------------------------------------------

        st.divider()

        st.download_button(
            "Unduh Data Konvergensi CSV",
            data=konvergensi.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="hasil_konvergensi_dashboard.csv",
            mime="text/csv",
        )


# ============================================================
# 8. FOOTER
# ============================================================

st.divider()

st.caption(
    "Proyek Dinamika Rotasi dan Karakteristik Getaran Rotor pada Kipas Angin "
    "| Dashboard Hasil Simulasi RK4"
)
