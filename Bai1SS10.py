# Phân tích 
# Đề bài đưa cho chúng ta 1 bài yêu cầu chúng ta làm 1 menu gồm 5 chức năng 
# Để làm được menu này thì ta chạy 1 vòng lặp while và nó kết thúc khi người dùng ấn 5 là break ra khỏi vòng lặp 
# Ở chức năng đầu tiên là xem chi tiết giỏ hàng và tổng tiền
# Để làm được chức năng 1 thì chúng ta cần duyệt 1 vòng for để in ra tất cả sản phẩm, còn tạo thêm 1 biến sum để tính tổng cộng dồn vào sau mỗi lần lặp 
# Chức năng số 2 là thêm sản phẩm hoặc tăng số lượng 
# Nếu mã sản phẩm đã tồn tại thì chỉ cộng thêm số lượng còn nếu không tồn tại thì thêm tên, mã sản phẩm và số lượng vào 
# Tiếp đến với chức năng thứ 3 là cập nhật 
# Đầu tiên là yêu cầu người dùng nhập mã sản phẩm và số lượng cần cập nhật, nếu nó không tồn tại thì in ra thông báo còn nếu tồn tại thì tiếp tục thực hiện cập nhật 
# Và cuối cùng là chức năng xóa sản phẩm, để xóa thì yêu cầu người dùng nhập vào mã sản phẩm muốn xóa, nếu có sản phẩm thì thực hiện xóa, nếu không có thì in ra thông báo 
# Và chương trình kết thúc khoi người dùng ấn chức năng 5 là kết thúc chương trình 

# Viết code 

cart_items = [
["P001", "Dien thoai iPhone 15", 1, 25000000],
["P002", "Op lung Silicon", 2, 150000]
]

while True:
    choose = input("""===== SHOPEE CART MANAGEMENT SYSTEM =====
1. Xem chi tiết giỏ hàng và tính tổng tiền
2. Thểm sản phẩm mới / Cộng dồn sản phẩm
3. Cập nhật số lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
Mời bạn chọn chức năng (1-5): """)
    match choose:
        case "1":
            print()
            print("--- CHI TIẾT GIỎ HÀNG ---")
            print(f"{"STT": <5} | {"Mã SP": <10} | {"Tên Sản Phẩm": <30} | {"SL": <5} | {"Đơn giá": <15} | {"Thành tiền": <15}")
            print("------------------------------------------------------------------------------------------------------------------")
            sum_price = 0
            sum_quantity = 0
            for index,item in enumerate(cart_items):
                print(f"{index+1: <5} | {item[0]: <10} | {item[1]: <30} | {item[2]: <5} | {item[3]: <15} | {item[2]*item[3]: <15}")
                sum_price += item[2]*item[3]
                sum_quantity += item[2]
            print("------------------------------------------------------------------------------------------------------------------")
            print(f"Tổng số lượng sản phẩm trong giỏ: {sum_quantity}")
            print(f"Tổng số tiền phải thanh toán: {sum_price}")
            print()
        case "2":
            id_item = input("Nhập mã sản phẩm cần thêm: ")
            name_item = input("Nhập tên sản phẩm cần thêm: ")
            quantity = int(input("Nhập số lượng sản phẩm: "))
            price_item = int(input("Nhập giá của sản phẩm: "))
            valid = True
            for index,item in enumerate(cart_items):
                id_item_in_invetory = item[0]
                if id_item == id_item_in_invetory:
                    cart_items[index][2] += quantity 
                    print("Thêm số lượng thành công")
                    print()
                    valid = False
                    break
            if valid == True:
                new_list = [id_item, name_item, quantity, price_item]
                cart_items.append(new_list)
                print("Thêm sản phẩm thành công")
                print()
        case "3":
            id_item = input("Nhập mã sản phẩm cần thay đổi")
            valid = True
            for index,item in enumerate(cart_items):
                id_item_in_invetory = item[0]
                if id_item == id_item_in_invetory:
                    new_quantity = int(input("Nhập số lượng sản phẩm mới: "))
                    cart_items[index][2] = new_quantity
                    print("Cập nhật sản phẩm thành công")
                    print()
                    valid = False 
                    break 
            if valid == True:
                print("Không tìm thấy sản phẩm")
                print()
        case "4":
            id_item = input("Nhập mã sản phẩm cần xóa")
            valid = True
            for index,item in enumerate(cart_items):
                id_item_in_invetory = item[0]
                if id_item == id_item_in_invetory:
                    cart_items.pop(index)
                    print("Xóa sản phẩm thành công")
                    print()
                    valid = False 
                    break 
            if valid == True:
                print("Không tìm thấy sản phẩm")
                print()
        case "5":
            print("=== CHƯƠNG TRÌNH KẾT THÚC ===")
            break 
        case _:
            print("Lựa chọn không hợp lệ")
            print()