import random 

patient_name = input("Nhập tên bệnh nhân: ")
gender = input("Nhập giới tính: ")
birth_year = int(input("Nhập năm sinh: "))
phone_number = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
symptom = input("Nhập triệu chứng ban đầu: ")
examination_fee = float(input("Nhập chi phí khám: ")) 

random_digits = random.randint(100,999) 
patient_id = f"BN{birth_year}{random_digits}"

print('\n--- THẺ BỆNH NHÂN ---')
print(f'Mã BN      : {patient_id}')
print(f'\nTên:       : {patient_name} ({type(patient_name).__name__})') 
print(f"Giới tính  : {gender} ({type(gender).__name__})")
print(f"Năm sinh   : {birth_year} ({type(birth_year).__name__})")
print(f"Điện thoại : {phone_number} ({type(phone_number).__name__})")
print(f"Email      : {email} ({type(email).__name__})")
print(f"Triệu chứng: {symptom} ({type(symptom).__name__})")
print(f"Chi phí    : {examination_fee} VND ({type(examination_fee).__name__})")