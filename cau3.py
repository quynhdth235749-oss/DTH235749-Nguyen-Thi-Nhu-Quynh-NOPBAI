from xml.dom.minidom import parse
import xml.dom.minidom
import os

FILE_NAME = "employees.xml"

def create_sample_xml_file():
    if not os.path.exists(FILE_NAME):
        xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<collection>
    <employee>
        <id>1</id>
        <name>Trần Duy Thanh</name>
    </employee>
    <employee>
        <id>2</id>
        <name>Lê Hoành Sử</name>
    </employee>
    <employee>
        <id>3</id>
        <name>Hồ Trung Thành</name>
    </employee>
</collection>
"""
        with open(FILE_NAME, 'w', encoding='utf-8') as f:
            f.write(xml_content)
        print(f"Đã tạo file mẫu '{FILE_NAME}'.")
    else:
        print(f"File '{FILE_NAME}' đã sẵn sàng.")

def read_xml_data(filename):
    if not os.path.exists(filename):
        print(f"Lỗi: Không tìm thấy file '{filename}'. Vui lòng đảm bảo file đã được tạo.")
        return

    try:
        DOMTree = xml.dom.minidom.parse(filename)
        collection = DOMTree.documentElement
        employees = collection.getElementsByTagName("employee")
        
        print("\n--- DANH SÁCH NHÂN VIÊN TỪ XML (SỬ DỤNG DOM) ---")
        print("ID\tTên Nhân Viên")
        print("-----------------------------------")
        for employee in employees:
            tag_id = employee.getElementsByTagName('id')[0] 
            employee_id = tag_id.childNodes[0].data.strip() 
            tag_name = employee.getElementsByTagName('name')[0]
            employee_name = tag_name.childNodes[0].data.strip()

            print(f"{employee_id}\t{employee_name}")
            
        print("-----------------------------------")

    except Exception as e:
        print(f"Đã xảy ra lỗi trong quá trình xử lý XML: {e}")
if __name__ == "__main__":
    create_sample_xml_file()
    read_xml_data(FILE_NAME)