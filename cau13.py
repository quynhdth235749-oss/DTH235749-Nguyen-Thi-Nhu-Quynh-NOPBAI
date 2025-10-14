from xml.dom.minidom import parse
import xml.dom.minidom
import os

NHOM_THIET_BI_FILE = "nhomthietbi.xml"
THIET_BI_FILE = "ThietBi.xml"

def create_sample_xml_files():
    
    nhom_xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<nhomthietbis>
    <nhom>
        <ma>n1</ma>
        <ten>Nhóm 1</ten>
    </nhom>
    <nhom>
        <ma>n2</ma>
        <ten>Nhóm 2</ten>
    </nhom>
    <nhom>
        <ma>n3</ma>
        <ten>Nhóm 3</ten>
    </nhom>
</nhomthietbis>
"""

    thietbi_xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<thietbis>
    <thietbi>
        <ma>tb1</ma>
        <ten>Thiết bị 1</ten>
        <manhom>n1</manhom>
    </thietbi>
    <thietbi>
        <ma>tb2</ma>
        <ten>Thiết bị 2</ten>
        <manhom>n2</manhom>
    </thietbi>
    <thietbi>
        <ma>tb3</ma>
        <ten>Thiết bị 3</ten>
        <manhom>n1</manhom>
    </thietbi>
    <thietbi>
        <ma>tb4</ma>
        <ten>Thiết bị 4</ten>
        <manhom>n3</manhom>
    </thietbi>
    <thietbi>
        <ma>tb5</ma>
        <ten>Thiết bị 5</ten>
        <manhom>n2</manhom>
    </thietbi>
</thietbis>
"""
    if not os.path.exists(NHOM_THIET_BI_FILE):
        with open(NHOM_THIET_BI_FILE, 'w', encoding='utf-8') as f:
            f.write(nhom_xml_content)
        print(f"Đã tạo file mẫu '{NHOM_THIET_BI_FILE}'.")
    if not os.path.exists(THIET_BI_FILE):
        with open(THIET_BI_FILE, 'w', encoding='utf-8') as f:
            f.write(thietbi_xml_content)
        print(f"Đã tạo file mẫu '{THIET_BI_FILE}'.")

def get_tag_data(element, tag_name):
    try:
        return element.getElementsByTagName(tag_name)[0].childNodes[0].data.strip()
    except (IndexError, AttributeError):
        return "N/A" 

def read_nhom_thiet_bi():
    print("\n=============================================")
    print("         ĐỌC DANH SÁCH NHÓM THIẾT BỊ")
    print("=============================================")
    
    if not os.path.exists(NHOM_THIET_BI_FILE):
        print(f"Lỗi: Không tìm thấy file '{NHOM_THIET_BI_FILE}'.")
        return

    try:
        DOMTree = xml.dom.minidom.parse(NHOM_THIET_BI_FILE)
        collection = DOMTree.documentElement
        
        nhom_list = collection.getElementsByTagName("nhom")
        
        print(f"{'Mã Nhóm':<15}{'Tên Nhóm':<30}")
        print("-" * 45)
        
        for nhom in nhom_list:
            ma = get_tag_data(nhom, 'ma')
            ten = get_tag_data(nhom, 'ten')
            print(f"{ma:<15}{ten:<30}")
            
        print("---------------------------------------------")

    except Exception as e:
        print(f"Đã xảy ra lỗi khi đọc file {NHOM_THIET_BI_FILE}: {e}")

def read_thiet_bi():
    print("\n=============================================")
    print("         ĐỌC DANH SÁCH THIẾT BỊ")
    print("=============================================")
    
    if not os.path.exists(THIET_BI_FILE):
        print(f"Lỗi: Không tìm thấy file '{THIET_BI_FILE}'.")
        return

    try:
        DOMTree = xml.dom.minidom.parse(THIET_BI_FILE)
        collection = DOMTree.documentElement
        
        thietbi_list = collection.getElementsByTagName("thietbi")
        
        print(f"{'Mã TB':<10}{'Tên Thiết Bị':<30}{'Mã Nhóm':<15}")
        print("-" * 55)
        
        for tb in thietbi_list:
            ma = get_tag_data(tb, 'ma')
            ten = get_tag_data(tb, 'ten')
            ma_nhom = get_tag_data(tb, 'manhom')
            print(f"{ma:<10}{ten:<30}{ma_nhom:<15}")
            
        print("---------------------------------------------")

    except Exception as e:
        print(f"Đã xảy ra lỗi khi đọc file {THIET_BI_FILE}: {e}")

if __name__ == "__main__":
    create_sample_xml_files()
    read_nhom_thiet_bi()

    read_thiet_bi()
