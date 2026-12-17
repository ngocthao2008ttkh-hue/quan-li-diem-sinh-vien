import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


st.title("QUẢN LÝ ĐIỀM SINH VIÊN-")

# 1. Dữ liệu 10 sinh viên
data = {
    "Họ và tên": [
        "Nguyễn Văn An",
        "Trần Thị Bình",
        "Lê Minh Chi",
        "Phạm Quốc Dũng",
        "Hoàng Thu Hà",
        "Võ Ngọc Lan",
        "Đặng Tuấn Minh",
        "Bùi Khánh Nam",
        "Đỗ Phương Phúc",
        "Ngô Thùy Trang"
    ],
    "Điểm chuyên cần": [9.0, 8.5, 7.0, 9.5, 8.0, 6.5, 9.0, 7.5, 8.0, 9.5],
    "Điểm giữa kỳ": [7.5, 8.0, 6.0, 8.5, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    "Điểm cuối kỳ": [8.0, 8.5, 6.5, 9.5, 7.0, 6.0, 8.5, 7.0, 7.5, 9.5]
}

df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df['Tong_ket'] = 0.2 * df['Điểm chuyên cần'] + 0.3 * df['Điểm giữa kỳ'] + 0.5 * df['Điểm cuối kỳ']

# 3. Xếp loại sinh viên
def phan_loai(score):
    if score >= 8.5:
        return 'Giỏi'
    elif score >= 7.0:
        return 'Khá'
    elif score >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xep_loai'] = df['Tong_ket'].apply(phan_loai)

# --- HIỂN THỊ TRÊN WEB APP ---

# Hiển thị bảng điểm
st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df)

# Thống kê
st.subheader("Thống kê lớp học")
mean_score = df['Tong_ket'].mean()
max_student = df.loc[df['Tong_ket'].idxmax()]
min_student = df.loc[df['Tong_ket'].idxmin()]
passed_count = len(df[df['Tong_ket'] >= 5.0])

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Điểm trung bình lớp", f"{mean_score:.2f}")
with col2:
    st.metric("Điểm cao nhất", f"{max_student['Tong_ket']:.2f}", f"{max_student['Họ và tên']}")
with col3:
    st.metric("Điểm thấp nhất", f"{min_student['Tong_ket']:.2f}", f"{min_student['Họ và tên']}")
with col4:
    st.metric("Số sinh viên đạt", f"{passed_count}/{len(df)}")

# Danh sách xổ xuống (Selectbox) để chọn sinh viên
st.subheader("Tra cứu thông tin sinh viên")
selected_student = st.selectbox("Chọn một sinh viên:", df['Họ và tên'])

student_info = df[df['Họ và tên'] == selected_student].iloc[0]
st.write(f"**Điểm chuyên cần:** {student_info['Điểm chuyên cần']}")
st.write(f"**Điểm giữa kỳ:** {student_info['Điểm giữa kỳ']}")
st.write(f"**Điểm cuối kỳ:** {student_info['Điểm cuối kỳ']}")
st.write(f"**Điểm tổng kết:** {student_info['Tong_ket']:.2f}")
st.write(f"**Xếp loại:** {student_info['Xep_loai']}")

# Biểu đồ cột thể hiện điểm tổng kết của 10 sinh viên
st.subheader("Biểu đồ cột điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df['Họ và tên'], df['Tong_ket'], color='skyblue', edgecolor='black')
ax.set_title('Biểu đồ điểm tổng kết của 10 sinh viên', fontsize=14, fontweight='bold')
ax.set_xlabel('Họ và tên sinh viên', fontsize=12)
ax.set_ylabel('Điểm tổng kết', fontsize=12)
plt.xticks(rotation=45, ha='right')
ax.grid(axis='y', linestyle='--', alpha=0.7)
st.pyplot(fig)

# Nguyễn Ngọc Thảo stt 40
st.markdown("---")
st.markdown("<small style='color: gray;'>Người thực hiện: Nguyễn Ngọc Thảo | MSSV: 40</small>", unsafe_allowed_html=True)
