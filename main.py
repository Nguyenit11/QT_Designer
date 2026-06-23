import requests
import json
import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidgetItem, QHeaderView
from PyQt6 import QtWidgets, uic

# Gọi API để lấy dữ liệu thời tiết
api_key = "c90f23eacc2d4978b7491753261906" # Thay bằng API key của bạn
city = "Hanoi"
url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"

respone = requests.get(url)
print('dữ liệu thời thiết đã lấy:', respone.json())
# 'w': Chế độ ghi (write) - mở file để ghi, tạo file mới nếu chưa tồn tại hoặc ghi đè nếu file đã tồn tại
# 'f': Tên biến tắt (alias) đại diện cho đối tượng file đã mở, dùng để thao tác ghi dữ liệu vào file
with open('thoitiet.json', 'w', encoding='utf-8') as f:
    json.dump(respone.json(), f)
print('dữ liệu thời thiết đã ghi vào file thoitiet.json')

# Hoạt động giao diện chính
class giaoDien(QMainWindow):
    def __init__(self):
        super().__init__()
        # Tải file giao diện được thiết kế từ Qt Designer
        uic.loadUi("giaodien.ui", self) 

        self.updateGiaoDien()

        self.comboBoxDiaDiem.currentIndexChanged.connect(self.chuyenDiaDiem)

    def updateGiaoDien(self):
        with open('thoitiet.json', 'r', encoding='utf-8') as f:
            dataDictonary = json.load(f)
            
        self.lineEditDiaDiem.setText(dataDictonary['location']['name']) 
        self.lineEditQuocGia.setText(dataDictonary['location']['country'])
        self.lineEditToaDo.setText(str(dataDictonary['location']['lat']) + ',' + str(dataDictonary['location']['lon']))
        self.labelThoiGian.setText(dataDictonary['location']['localtime'])

        self.lineEditNhietDo.setText(str(dataDictonary['current']['temp_c']))
        self.lineEditNhietDoTB.setText(str(dataDictonary['current']['heatindex_c']))
        self.lineEditSucGio.setText(str(dataDictonary['current']['wind_kph']))
        self.lineEditHuongGio.setText(str(dataDictonary['current']['wind_dir']))
        self.lineEditApSuatKQ.setText(str(dataDictonary['current']['pressure_mb'])) 
        self.lineEditDoAm.setText(str(dataDictonary['current']['humidity']))
        self.lineEditTiLeMay.setText(str(dataDictonary['current']['cloud']))
        self.lineEditTamNhin.setText(str(dataDictonary['current']['vis_km']))

    def chuyenDiaDiem(self):
        diaDiem = self.comboBoxDiaDiem.currentText()
        url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={diaDiem}"

        respone = requests.get(url)
        print('dữ liệu thời thiết đã lấy:', respone.json())
        # 'w': Chế độ ghi (write) - mở file để ghi, tạo file mới nếu chưa tồn tại hoặc ghi đè nếu file đã tồn tại
        # 'f': Tên biến tắt (alias) đại diện cho đối tượng file đã mở, dùng để thao tác ghi dữ liệu vào file
        with open('thoitiet.json', 'w', encoding='utf-8') as f:
            json.dump(respone.json(), f)
        print('dữ liệu thời thiết đã ghi vào file thoitiet.json')
        self.updateGiaoDien()

khoiChayHeThong = QApplication(sys.argv)
manHinh = giaoDien()
manHinh.show()
chayPhanMem = khoiChayHeThong.exec()
sys.exit(chayPhanMem)
