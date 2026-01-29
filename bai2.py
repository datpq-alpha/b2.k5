import streamlit as st
import pandas as pd
data = {
  'Thời gian': ['12-05-2023','26-05-2023','30-05-2023','10-06-2023','25-06-2023'],
  'Nội dung': ['Phù! Cuối cùng cũng thi xong rồi.','Kết quả khá tốt nha.','Hẹn gặp lại các bạn sau hè.','Nước xanh quá.','Huhu, cao quá, muốn về cơ.'],
  'Địa điểm': ['Hà Nội','Hà Nội','Hà Nội','Nha Trang','Sơn La'],
  'Cảm xúc': [
      "\U0001F62E\u200D\U0001F4A8",  # 😮‍💨
      "\U0001F970",                  # 🥰
      "\U0001F60A",                  # 😊
      "\U0001F973",                  # 🥳
      "\U0001F631"                   # 😱
  ]
}

df = pd.DataFrame(data)
df.to_csv('bai5.2.csv', index=False, encoding='utf-8-sig')
st.dataframe(pd.read_csv('bai5.2.csv'))
# in nội dung bài 1
data2 = {
  'Thành phố': ['HN', 'Đà Nẵng', 'Cần Thơ'],
  'Thông tin chung': ['Nhiều mây', 'Mưa', 'Ít mây'],
  'Nhiệt độ': [23, 26, 27],
  'Chất lượng KK': ['Xấu', 'Vừa phải', 'Xấu'],
  'Tốc độ gió': [7, 17, 4]
}
st.dataframe(pd.DataFrame(data2))
