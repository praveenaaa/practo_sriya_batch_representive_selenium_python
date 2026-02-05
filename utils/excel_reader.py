import openpyxl

def read_test_data(path):
    wb = openpyxl.load_workbook(path)
    sheet = wb["Sheet1"]
    return {
        "wrong_username": sheet.cell(2,1).value,
        "username": sheet.cell(2,2).value,
        "password": sheet.cell(2,3).value,
        "location": sheet.cell(2,4).value,
        "health_issue": sheet.cell(2,5).value,
        "health_issue1": sheet.cell(2,6).value,
        "patient_name": sheet.cell(2,7).value,
        "patient_age": sheet.cell(2,8).value,
        "wrong_email": sheet.cell(2,9).value,
    }
