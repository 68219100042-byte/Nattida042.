#สามารถเปลี่ยนชื่อไฟล์ได้ ตรงคำว่า testapp แต่ละต้องตรงกับด้านล่าง
import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="โปรแกรมจองตั๋วรถทัวร์",
    page_icon="🎟️"
)

#กำหนดราคาตั๋ว
prices = {
    "ลพบุรี-กรุงเทพฯ":200,
    "ลพบุรี-ชลบุรี":350,
    "ลพบุรี-เชียงใหม่":450
}

#แสดงหัวข้อเว็บไซต์
st.title("🎟️จองตั๋วรถทัวร์ ")
st.write("ระบบจำหน่ายตั๋วออนไลน์")

st.divider()

#แสดงประเภทตั๋ว
st.subheader("ประเภทตั๋ว")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("ลพบุรี-กรุงเทพฯ")
  st.write("200 บาท")

with col2:
  st.info("ลพบุรี-ชลบุรี")
  st.write("350 บาท")

with col3:
  st.info("ลพบุรี-เชียงใหม่")
  st.write("450 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งซื้อ")
name = st.text_input("ชื่อผู้ซื้อ")
ticket = st.selectbox(
    "เลือกประเภทตั๋ว",
    ["ลพบุรี-กรุงเทพฯ","ลพบุรี-ชลบุรี","ลพบุรี-เชียงใหม่"]
)
quantity = st.number_input(
    "จำนวนตั๋ว",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคาตั๋ว
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อตั๋ว: ",price,"บาท")
st.write("จำนวน: ",quantity,"ใบ")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งซื้อ"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้ซื้อ")
  else:
    st.success("สั่งซื้อตั๋วเรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้ซื้อ:",name)
    st.write("ประเภทตั๋ว:",ticket)
    st.write("จำนวน:",quantity,"ใบ")
    st.write("ราคาต่อตั๋ว:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("โปรแกรมจองตั๋วรถทัวร์")
