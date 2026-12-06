

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Kalkulator Download",
    page_icon="⬇️",
    layout="centered"
)

st.title("⬇️ KALKULATOR ESTIMASI DOWNLOAD")
st.write("Hitung estimasi waktu download berdasarkan kecepatan internet dan ukuran berkas.")

st.divider()

st.subheader("Input Data")

col1, col2 = st.columns(2)

with col1:
    speed = st.number_input(
        "Kecepatan Internet (Mbps)",
        min_value=0.01,
        value=100.0,
        step=1.0
    )

with col2:
    file_size = st.number_input(
        "Ukuran Berkas",
        min_value=0.01,
        value=100.0,
        step=1.0
    )

unit = st.selectbox(
    "Satuan Ukuran Berkas",
    ["KB", "MB", "GB", "TB"]
)

efficiency = st.slider(
    "Efisiensi Jaringan (%)",
    10, 100, 85
)

# Konversi ukuran ke MB
conversion = {
    "KB": 1 / 1024,
    "MB": 1,
    "GB": 1024,
    "TB": 1024 * 1024
}

size_mb = file_size * conversion[unit]

# Kecepatan efektif
effective_mbps = speed * efficiency / 100

# Mbps menjadi MB/s
speed_MBps = effective_mbps / 8

# Menghitung waktu download
time_seconds = size_mb / speed_MBps

def format_time(seconds):
    seconds = int(round(seconds))
    days, seconds = divmod(seconds, 86400)
    hours, seconds = divmod(seconds, 3600)
    minutes, seconds = divmod(seconds, 60)

    result = []
    if days:
        result.append(f"{days} hari")
    if hours:
        result.append(f"{hours} jam")
    if minutes:
        result.append(f"{minutes} menit")
    if seconds or not result:
        result.append(f"{seconds} detik")

    return " ".join(result)

st.divider()
st.subheader("Hasil Perhitungan")

c1, c2 = st.columns(2)

with c1:
    st.metric(
        "Kecepatan Download",
        f"{speed_MBps:.2f} MB/s"
    )

with c2:
    st.metric(
        "Estimasi Waktu",
        format_time(time_seconds)
    )

st.success(
    f"""
    Ukuran Berkas: {size_mb:,.2f} MB

    Kecepatan Internet: {speed:.2f} Mbps

    Efisiensi Jaringan: {efficiency}%

    Waktu Download: {time_seconds:,.2f} detik
    """
)

# Membuat laporan CSV
data = pd.DataFrame([{
    "Kecepatan Internet Mbps": speed,
    "Efisiensi Jaringan": efficiency,
    "Kecepatan Download MBps": speed_MBps,
    "Ukuran Berkas": file_size,
    "Satuan": unit,
    "Ukuran Berkas MB": size_mb,
    "Estimasi Detik": time_seconds,
    "Estimasi Waktu": format_time(time_seconds)
}])

csv = data.to_csv(index=False).encode("utf-8-sig")

st.download_button(
    label="⬇️ DOWNLOAD HASIL PERHITUNGAN",
    data=csv,
    file_name="hasil_kalkulator_download.csv",
    mime="text/csv",
    use_container_width=True
)

st.divider()

st.caption(
    "Kalkulator Estimasi Download | Python & Streamlit"
)
st.caption(
    "Rumus: Waktu Download = Ukuran Berkas (MB) × 8 / "
    "Kecepatan Efektif (Mbps)."
)

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Kalkulator Download",
        page_icon="⬇️",
            layout="centered"
            )

            st.title("⬇️ KALKULATOR ESTIMASI DOWNLOAD")
            st.write("Hitung estimasi waktu download berdasarkan kecepatan internet dan ukuran berkas.")

            st.divider()

            st.subheader("Input Data")

            col1, col2 = st.columns(2)

            with col1:
                speed = st.number_input(
                        "Kecepatan Internet (Mbps)",
                                min_value=0.01,
                                        value=100.0,
                                                step=1.0
                                                    )

                                                    with col2:
                                                        file_size = st.number_input(
                                                                "Ukuran Berkas",
                                                                        min_value=0.01,
                                                                                value=100.0,
                                                                                        step=1.0
                                                                                            )

                                                                                            unit = st.selectbox(
                                                                                                "Satuan Ukuran Berkas",
                                                                                                    ["KB", "MB", "GB", "TB"]
                                                                                                    )

                                                                                                    efficiency = st.slider(
                                                                                                        "Efisiensi Jaringan (%)",
                                                                                                            10, 100, 85
                                                                                                            )

                                                                                                            # Konversi ukuran ke MB
                                                                                                            conversion = {
                                                                                                                "KB": 1 / 1024,
                                                                                                                    "MB": 1,
                                                                                                                        "GB": 1024,
                                                                                                                            "TB": 1024 * 1024
                                                                                                                            }

                                                                                                                            size_mb = file_size * conversion[unit]

                                                                                                                            # Kecepatan efektif
                                                                                                                            effective_mbps = speed * efficiency / 100

                                                                                                                            # Mbps menjadi MB/s
                                                                                                                            speed_MBps = effective_mbps / 8

                                                                                                                            # Menghitung waktu download
                                                                                                                            time_seconds = size_mb / speed_MBps

                                                                                                                            def format_time(seconds):
                                                                                                                                seconds = int(round(seconds))
                                                                                                                                    days, seconds = divmod(seconds, 86400)
                                                                                                                                        hours, seconds = divmod(seconds, 3600)
                                                                                                                                            minutes, seconds = divmod(seconds, 60)

                                                                                                                                                result = []
                                                                                                                                                    if days:
                                                                                                                                                            result.append(f"{days} hari")
                                                                                                                                                                if hours:
                                                                                                                                                                        result.append(f"{hours} jam")
                                                                                                                                                                            if minutes:
                                                                                                                                                                                    result.append(f"{minutes} menit")
                                                                                                                                                                                        if seconds or not result:
                                                                                                                                                                                                result.append(f"{seconds} detik")

                                                                                                                                                                                                    return " ".join(result)

                                                                                                                                                                                                    st.divider()
                                                                                                                                                                                                    st.subheader("Hasil Perhitungan")

                                                                                                                                                                                                    c1, c2 = st.columns(2)

                                                                                                                                                                                                    with c1:
                                                                                                                                                                                                        st.metric(
                                                                                                                                                                                                                "Kecepatan Download",
                                                                                                                                                                                                                        f"{speed_MBps:.2f} MB/s"
                                                                                                                                                                                                                            )

                                                                                                                                                                                                                            with c2:
                                                                                                                                                                                                                                st.metric(
                                                                                                                                                                                                                                        "Estimasi Waktu",
                                                                                                                                                                                                                                                format_time(time_seconds)
                                                                                                                                                                                                                                                    )

                                                                                                                                                                                                                                                    st.success(
                                                                                                                                                                                                                                                        f"""
                                                                                                                                                                                                                                                            Ukuran Berkas: {size_mb:,.2f} MB

                                                                                                                                                                                                                                                                Kecepatan Internet: {speed:.2f} Mbps

                                                                                                                                                                                                                                                                    Efisiensi Jaringan: {efficiency}%

                                                                                                                                                                                                                                                                        Waktu Download: {time_seconds:,.2f} detik
                                                                                                                                                                                                                                                                            """
                                                                                                                                                                                                                                                                            )

                                                                                                                                                                                                                                                                            # Membuat laporan CSV
                                                                                                                                                                                                                                                                            data = pd.DataFrame([{
                                                                                                                                                                                                                                                                                "Kecepatan Internet Mbps": speed,
                                                                                                                                                                                                                                                                                    "Efisiensi Jaringan": efficiency,
                                                                                                                                                                                                                                                                                        "Kecepatan Download MBps": speed_MBps,
                                                                                                                                                                                                                                                                                            "Ukuran Berkas": file_size,
                                                                                                                                                                                                                                                                                                "Satuan": unit,
                                                                                                                                                                                                                                                                                                    "Ukuran Berkas MB": size_mb,
                                                                                                                                                                                                                                                                                                        "Estimasi Detik": time_seconds,
                                                                                                                                                                                                                                                                                                            "Estimasi Waktu": format_time(time_seconds)
                                                                                                                                                                                                                                                                                                            }])

                                                                                                                                                                                                                                                                                                            csv = data.to_csv(index=False).encode("utf-8-sig")

                                                                                                                                                                                                                                                                                                            st.download_button(
                                                                                                                                                                                                                                                                                                                label="⬇️ DOWNLOAD HASIL PERHITUNGAN",
                                                                                                                                                                                                                                                                                                                    data=csv,
                                                                                                                                                                                                                                                                                                                        file_name="hasil_kalkulator_download.csv",
                                                                                                                                                                                                                                                                                                                            mime="text/csv",
                                                                                                                                                                                                                                                                                                                                use_container_width=True
                                                                                                                                                                                                                                                                                                                                )

                                                                                                                                                                                                                                                                                                                                st.divider()

                                                                                                                                                                                                                                                                                                                                st.caption(
                                                                                                                                                                                                                                                                                                                                    "Kalkulator Estimasi Download | Python & Streamlit"
                                                                                                                                                                                                                                                                                                                                    )
                                                                                                                                                                                                                                                                                                                                    st.caption(
                                                                                                                                                                                                                                                                                                                                        "Rumus: Waktu Download = Ukuran Berkas (MB) × 8 / "
                                                                                                                                                                                                                                                                                                                                            "Kecepatan Efektif (Mbps)."
                                                                                                                                                                                                                                                                                                                                            )
                                                                                                                                                                                                                                                                                                                                            