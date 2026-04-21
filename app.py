import streamlit as st
import pandas as pd

st.set_page_config(page_title="Hệ thống EPSS Nội bộ", layout="wide")

st.title("🚀 Hệ thống hỗ trợ hiệu suất (EPSS)")
st.write("Tra cứu nhanh quy trình và hướng dẫn xử lý tình huống.")

# Kết nối với Google Sheet (Thay link CSV của bạn vào đây)
sheet_url = "LINK_CSV_CỦA_BẠN_Ở_BƯỚC_1"

@st.cache_data
def load_data():
    return pd.read_csv(sheet_url)

df = load_data()

# Thanh tìm kiếm
query = st.text_input("Nhập từ khóa cần tra cứu (ví dụ: DISC, GROW, kỹ thuật bán hàng...):")

if query:
    # Lọc dữ liệu dựa trên từ khóa
    results = df[df.apply(lambda row: query.lower() in row.astype(str).str.lower().values, axis=1)]
    
    if not results.empty:
        for i, row in results.iterrows():
            with st.expander(f"📌 {row['Mô đun']}: {row['Tình huống']}"):
                st.write(f"**Hướng dẫn:** {row['Hướng dẫn xử lý']}")
                if pd.notna(row['Link tài liệu']):
                    st.markdown(f"[Xem chi tiết tài liệu tại đây]({row['Link tài liệu']})")
    else:
        st.warning("Không tìm thấy kết quả phù hợp.")