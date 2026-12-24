import streamlit as st
import pandas as Bangdulieu
import matplotlib.pyplot as plt
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
ten = [
    "Phan Thanh Tâm", "Đình Cao Tuệ", "Trần Ngọc Trân",
    "Nguyễn Tấn Lực", "Đặng Thiện", "Trần Nghĩa",
    "Lê Hà", "Trần Tuấn", "Phan Hiền", "Nguyễn Thúy"
]
dcc = [9.0, 9.5, 8.5, 9.0, 7.5, 9.5, 10.0, 6.0, 8.5, 9.0]
dgk = [10.0, 9.0, 8.5, 9.5, 8.0, 8.0, 8.5, 4.0, 9.0, 9.5]
dck = [8.0, 9.0, 9.5, 8.5, 7.5, 4.5, 3.0, 3.5, 6.5, 9.0]

dulieu = {
    "Họ và tên": ten,
    "Điểm chuyên cần": dcc,
    "Điểm giữa kỳ": dgk,
    "Điểm cuối kỳ": dck
}
Bang = Bangdulieu.DataFrame(dulieu)
Bang["Điểm tổng kết"] = Bang["Điểm chuyên cần"]*0.2 + Bang["Điểm giữa kỳ"]*0.3 + Bang["Điểm cuối kỳ"]*0.5
Bang["Xếp loại"] = Bangdulieu.cut(
    Bang["Điểm tổng kết"],
    bins=[0, 5.0, 7.0, 8.5, 10.0],
    labels=["Yếu", "Trung bình", "Khá", "Giỏi"],
    include_lowest=True
)
st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(Bang)
st.subheader("Thống kê lớp học")
diem_tb = round(Bang["Điểm tổng kết"].mean(), 2)
so_dat = (Bang["Điểm tổng kết"] >= 5).sum()

sv_cao = Bang[Bang["Điểm tổng kết"] == Bang["Điểm tổng kết"].max()]
sv_thap = Bang[Bang["Điểm tổng kết"] == Bang["Điểm tổng kết"].min()]

st.write(f"**Điểm trung bình của lớp:** {diem_tb}")
st.write(f"**Số sinh viên đạt (≥ 5.0):** {so_dat}")
st.write(f"**Sinh viên điểm cao nhất:** {sv_cao['Họ và tên'].values[0]} ({sv_cao['Điểm tổng kết'].values[0]})")
st.write(f"**Sinh viên điểm thấp nhất:** {sv_thap['Họ và tên'].values[0]} ({sv_thap['Điểm tổng kết'].values[0]})")
st.subheader("Tra cứu điểm từng sinh viên")
chon_sv = st.selectbox("Chọn một sinh viên:", Bang["Họ và tên"])
thong_tin_sv = Bang[Bang["Họ và tên"] == chon_sv].iloc[0]

st.write(f"- **Điểm chuyên cần:** {thong_tin_sv['Điểm chuyên cần']}")
st.write(f"- **Điểm giữa kỳ:** {thong_tin_sv['Điểm giữa kỳ']}")
st.write(f"- **Điểm cuối kỳ:** {thong_tin_sv['Điểm cuối kỳ']}")
st.write(f"- **Điểm tổng kết:** {thong_tin_sv['Điểm tổng kết']:.2f}")
st.write(f"- **Xếp loại:** {thong_tin_sv['Xếp loại']}")
st.subheader("Biểu đồ cột điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots()
ax.barh(Bang["Họ và tên"], Bang["Điểm tổng kết"])
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Tên sinh viên")
ax.set_xlim(0, 10)
ax.invert_yaxis()
st.pyplot(fig)
st.caption("Người tạo ứng dụng: Phan Huỳnh Thanh Tâm - MSSV: 052208001246")
