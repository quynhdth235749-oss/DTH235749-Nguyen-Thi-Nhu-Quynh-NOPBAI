import xlsxwriter
import os

EXCEL_FILE_NAME = 'Bao_Cao_Ban_Hang.xlsx'

LOGO_FILE_NAME = 'logo_UEL.png' 

def create_sales_report():
    """
    Sử dụng xlsxwriter để tạo file Excel báo cáo bán hàng với định dạng và logo.
    """
    print(f"Bắt đầu tạo file Excel: {EXCEL_FILE_NAME}...")
    
    try:
        workbook = xlsxwriter.Workbook(EXCEL_FILE_NAME)
        worksheet = workbook.add_worksheet('Báo Cáo')
        bold_format = workbook.add_format({'bold': True, 'align': 'center', 'valign': 'vcenter', 'border': 1, 'bg_color': '#D9D9D9'})
        number_format = workbook.add_format({'num_format': '#,##0', 'align': 'right', 'valign': 'vcenter', 'border': 1})
        text_format = workbook.add_format({'align': 'left', 'valign': 'vcenter', 'border': 1})
        title_format = workbook.add_format({'bold': True, 'font_size': 16, 'align': 'center', 'valign': 'vcenter'})
        worksheet.set_column('A:A', 5, text_format)   
        worksheet.set_column('B:B', 15, text_format) 
        worksheet.set_column('C:C', 25, text_format)  
        worksheet.set_column('D:D', 15, number_format) 
        worksheet.set_column('E:E', 15, number_format) 
        
        worksheet.set_row(0, 30)
        if os.path.exists(LOGO_FILE_NAME):
            worksheet.insert_image('A1', LOGO_FILE_NAME, {'x_scale': 0.2, 'y_scale': 0.2, 'x_offset': 5, 'y_offset': 5})
            worksheet.merge_range('C1:E1', 'BÁO CÁO TỔNG KẾT BÁN HÀNG', title_format)
        else:
            print(f"\nCẢNH BÁO: Không tìm thấy file logo '{LOGO_FILE_NAME}'. Chỉ chèn tiêu đề bảng.")
            worksheet.merge_range('A1:E1', 'BÁO CÁO TỔNG KẾT BÁN HÀNG', title_format)
        worksheet.write('A3', 'STT', bold_format)
        worksheet.write('B3', 'MÃ SẢN PHẨM', bold_format)
        worksheet.write('C3', 'TÊN SẢN PHẨM', bold_format)
        worksheet.write('D3', 'SỐ LƯỢNG', bold_format)
        worksheet.write('E3', 'ĐƠN GIÁ', bold_format)
        
        data = [
            (1, 'SP1', 'Coca', 15, 15000),
            (2, 'SP2', 'Pepsi', 20, 18000),
            (3, 'SP3', 'Bia 333', 50, 14500),
            (4, 'SP4', 'Sữa Tươi', 10, 25000),
        ]
        
        row_num = 3
        
        for stt, ma, ten, sl, dg in data:
            worksheet.write(row_num, 0, stt, text_format)    # STT (Cột A)
            worksheet.write(row_num, 1, ma, text_format)     # Mã SP (Cột B)
            worksheet.write(row_num, 2, ten, text_format)    # Tên SP (Cột C)
            worksheet.write(row_num, 3, sl, number_format)   # Số Lượng (Cột D)
            worksheet.write(row_num, 4, dg, number_format)   # Đơn Giá (Cột E)
            row_num += 1
            
        workbook.close()
        print(f"\n✅ File Excel '{EXCEL_FILE_NAME}' đã được tạo thành công.")
        
    except Exception as e:
        print(f"Đã xảy ra lỗi: {e}")
if __name__ == "__main__":
    create_sales_report()
