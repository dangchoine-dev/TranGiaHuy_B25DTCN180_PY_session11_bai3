product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]
while True:
    choice = input("""
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình

Nhập lựa chọn của bạn: 
""")
    match choice:
        case '1':
            if product_list == []:
                print("Danh sách sản phẩm đang trống")
            else:
                print("\nDanh sách sản phẩm hiện tại:")
                for i, product in enumerate(product_list):
                    print(f"{i+1}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Số lượng: {product['quantity']}")
        case '2':
            product_id = input("Nhập mã sản phẩm: ").strip().upper()
            is_exist = False
            for product in product_list:
                if product["product_id"] == product_id:
                    is_exist = True
                    break
            if is_exist:
                print("Mã sản phẩm đã tồn tại")
                continue
            product_name = input("Nhập tên sản phẩm: ").strip()
            price = input("Nhập giá sản phẩm: ").strip()
            if not price.isdigit() or int(price) <= 0:
                print("Giá sản phẩm không hợp lệ")
                continue
            quantity = input("Nhập số lượng sản phẩm: ").strip()
            if not quantity.isdigit() or int(quantity) <= 0:
                print("Số lượng sản phẩm không hợp lệ")
                continue
            new_product = {
                "product_id": product_id,
                "product_name": product_name,
                "price": int(price),
                "quantity": int(quantity)
            }
            product_list.append(new_product)
            print("Thêm sản phẩm thành công!")
        case '3':
            product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            found_product = None
            for product in product_list:
                if product["product_id"] == product_id:
                    found_product = product
                    break
            if found_product is None:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")
                continue
            product_name = input("Nhập tên sản phẩm mới: ").strip()
            price = input("Nhập giá sản phẩm mới: ").strip()
            if not price.isdigit() or int(price) <= 0:
                print("Giá sản phẩm không hợp lệ")
                continue
            quantity = input("Nhập số lượng sản phẩm mới: ").strip()
            if not quantity.isdigit() or int(quantity) <= 0:
                print("Số lượng sản phẩm không hợp lệ")
                continue
            found_product["product_name"] = product_name
            found_product["price"] = int(price)
            found_product["quantity"] = int(quantity)
            print("Cập nhật sản phẩm thành công!")
        case '4':
            product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            found_product = None
            for product in product_list:
                if product["product_id"] == product_id:
                    found_product = product
                    break
            if found_product is None:
                print("Không tìm thấy mã sản phẩm cần xóa!")
            else:
                product_list.remove(found_product)
                print("Xóa sản phẩm thành công!")
        case '5':
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ!")