import csv 
with open('datacsv.csv', newline='') as f: 
    reader = csv.reader(f, delimiter=';', quoting=csv.QUOTE_NONE) 
    for row in reader: 
        print(row[0],"\t",row[1])
import os

# Tạo file CSV mẫu để đảm bảo chương trình chạy
def create_sample_csv():
    # Nội dung mẫu, sử dụng dấu ';' làm delimiter
    data = [
        ["sp1", "Cocacola"],
        ["sp2", "Bưởi 5 Roi"],
        ["sp3", "Bia 333"]
    ]
    
    # Ghi file
    with open('datacsv.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter=';')
        writer.writerows(data)
    print("Đã tạo file mẫu 'datacsv.csv' thành công.")

# Chạy lệnh này để tạo file trước khi đọc
# create_sample_csv()