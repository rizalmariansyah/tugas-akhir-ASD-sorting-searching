import streamlit as st
import pandas as pd

# Konfigurasi Halaman
st.set_page_config(page_title="Sorting & Searching Produk", layout="wide")

st.title("Web App Pengurutan & Pencarian Data Produk Barang")
st.markdown("*Tugas Akhir - Teknik Informatika by.rizal mariansyah (38)*")

# ================== DATA CONTOH ==================
data_contoh = {
    'Nama_Produk': ['terasi udang', 'gelas gambar one piece', 'Tumbler gambar One Piece', 
                    'Baju Floral Wanita', 'Mukena Premium', 'cangkir kopi', 
                    'baju Dress wanita', 'garam', 'masako', 'Sepatu Sneakers'],
    'Kategori': ['bahan Makanan', 'alat minuman', 'alat Minuman', 'Fashion', 'Fashion', 'alat minum', 
                 'Fashion', 'bahan Makanan', 'bahan makanan', 'Fashion'],
    'Harga': [25000, 15000, 45000, 85000, 120000, 95000, 135000, 35000, 12000, 175000],
    'Stok': [45, 120, 80, 30, 25, 40, 15, 200, 150, 22],
    'Berat_gram': [250, 1000, 400, 200, 500, 300, 250, 500, 150, 800],
    'Rating': [4.8, 4.5, 4.7, 4.9, 5.0, 4.6, 4.8, 4.9, 4.3, 4.4]
}

df_contoh = pd.DataFrame(data_contoh)

# ================== SIDEBAR ==================
st.sidebar.header("Input Data")
upload_file = st.sidebar.file_uploader("Upload file CSV (opsional)", type=['csv'])

if upload_file is not None:
    df = pd.read_csv(upload_file)
    st.sidebar.success("File CSV berhasil diupload!")
else:
    df = df_contoh.copy()
    st.sidebar.info("Menggunakan data contoh produk")

# ================== MAIN CONTENT ==================
st.subheader("Data Produk Asli")
st.dataframe(df, use_container_width=True)

# Search & Sort
col1, col2 = st.columns(2)

with col1:
    search_term = st.text_input(" Cari Produk", placeholder="Ketik nama, kategori, dll...")

with col2:
    kolom_sort = st.selectbox("Urutkan berdasarkan kolom", options=df.columns)
    urutan = st.radio("Urutan", ["Ascending (Naik)", "Descending (Turun)"], horizontal=True)

# Filtering & Sorting
df_filtered = df.copy()

if search_term:
    mask = df_filtered.apply(
        lambda row: row.astype(str).str.contains(search_term, case=False).any(), 
        axis=1
    )
    df_filtered = df_filtered[mask]

# Sorting
ascending = urutan == "Ascending (Naik)"
df_filtered = df_filtered.sort_values(by=kolom_sort, ascending=ascending)

# Hasil
st.subheader(f"Hasil Pencarian & Pengurutan ({len(df_filtered)} data)")
st.dataframe(df_filtered, use_container_width=True)

# Statistik
st.subheader("Statistik Singkat")
col_stat1, col_stat2, col_stat3 = st.columns(3)
col_stat1.metric("Total Harga", f"Rp {df_filtered['Harga'].sum():,}")
col_stat2.metric("Rata-rata Rating", f"{df_filtered['Rating'].mean():.2f}")
col_stat3.metric("Jumlah Produk", len(df_filtered))

# Download
csv = df_filtered.to_csv(index=False).encode('utf-8')
st.download_button(
    label="Download Hasil sebagai CSV",
    data=csv,
    file_name=f"produk_hasil_{search_term or 'semua'}.csv",
    mime='text/csv'
)

st.caption("Terima kasih dan sukses selalu ya ..!!!")