orders = [
    {"id": "DH01", "name": "iPhone 15 Pro Max", "price": 32000000},
    {"id": "DH02", "name": "Tai nghe AirPods Pro", "price": 5500000},
    {"id": "DH03", "name": "MacBook Pro M3 Max", "price": 65000000},
    {"id": "DH04", "name": "Chuot khong day", "price": 450000},
    {"id": "DH05", "name": "Samsung Galaxy S24", "price": 22000000},
]

students = [
    {
        "id": "SV01",
        "name": " Nguyen Van An ",
        "email": "an.nguyen@rikkei.edu.vn ",
        "phone": "0987654321",
    },
    {
        "id": "SV02",
        "name": "Tran Thi Bich",
        "email": "bich_gmail.com",
        "phone": "0912345678",
    },
    {
        "id": "SV03",
        "name": " Le Hoang Cuong",
        "email": "cuong@gmail.com ",
        "phone": "09876abcde",
    },
    {
        "id": "SV04",
        "name": "Pham Minh Dung ",
        "email": "dung@gmail.com",
        "phone": " 0355667788 ",
    },
]


total_revenue = 0
vip_count = 0
max_order = orders[0]
min_order = orders[0]
is_suspicious = False
suspicious_orders = []

for item in orders:
    price = item["price"]

    total_revenue += price

    if price >= 15000000:
        vip_count += 1

    if price > max_order["price"]:
        max_order = item
    if price < min_order["price"]:
        min_order = item

    if price > 50000000:
        is_suspicious = True
        suspicious_orders.append(item)

print(f"Tong doanh thu: {total_revenue:,} VND")
print(f"So don hang VIP (>= 15tr): {vip_count} don")
print(
    f"Don hang gia tri CAO NHAT: {max_order['id']} - {max_order['name']} ({max_order['price']:,} VND)"
)
print(
    f"Don hang gia tri THAP NHAT: {min_order['id']} - {min_order['name']} ({min_order['price']:,} VND)"
)

if is_suspicious:
    for susp in suspicious_orders:
        print(
            f"CANH BAO RUI RO: Phat hien don {susp['id']} co gia tri {susp['price']:,} VND > 50tr!"
        )
print(f"KET LUAN CAM CO: Co is_suspicious = {is_suspicious}\n")


def validate_student(email: str, phone: str):
    if email.count("@") != 1:
        return False, "Thieu @"
    if not (email.endswith(".com") or email.endswith(".edu.vn")):
        return False, "Sai dinh dang domain"

    if not phone.isdigit():
        return False, "SDT chua chu"
    if len(phone) != 10:
        return False, "SDT khong du 10 so"
    if not phone.startswith("0"):
        return False, "SDT khong bat dau bang 0"

    return True, ""


for sv in students:
    name = sv["name"].strip()
    email = sv["email"].strip()
    phone = sv["phone"].strip()

    is_valid, reason = validate_student(email, phone)

    if is_valid:
        print(f"[{sv['id']}] {name} | Email: {email} | SDT: {phone} -> HO SO HOP LE")
    else:
        print(
            f"[{sv['id']}] {name} | Email: {email} | SDT: {phone} -> KHONG HOP LE ({reason})"
        )
