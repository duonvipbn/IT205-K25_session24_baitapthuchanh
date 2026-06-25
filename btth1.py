class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True


    @property
    def get_price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available



menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]

menu_bar = """
=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===

1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình

==============================================
"""

while True:
    print(menu_bar)
    choice = input("Chọn chức năng (1-4): ").strip()
    print()

    if choice == "1":
    
        print("--- DANH SÁCH ĐỒ UỐNG ---\n")
        print(f"{'Mã món':<7} | {'Tên món':<16} | {'Giá bán':<7} | Trạng thái")
        print("-" * 50)
        
        for drink in menu:
            status = "Đang bán" if drink.is_available else "Ngừng bán"

            print(f"{drink.code:<7} | {drink.name:<16} | {drink.get_price:<7} | {status}")
            
    elif choice == "2":
  
        code = input("Nhập mã món: ").strip()
        
        duplicate = False
        for drink in menu:
            if drink.code.upper() == code.upper():
                duplicate = True
                break
        
        if duplicate:
            print("Mã món đã tồn tại trong hệ thống!")
            continue
            
        name = input("Nhập tên món: ").strip()
        
        try:
            price = int(input("Nhập giá bán: "))
            if price <= 0:
                print("Giá bán không hợp lệ!")
                continue
        except ValueError:
            print("Giá bán phải là một số nguyên hợp lệ!")
            continue
            
        new_drink = Drink(code, name, price)
        menu.append(new_drink)
        print(f"\nThành công: Đã thêm món {name} vào thực đơn!")

    elif choice == "3":
        code_to_update = input("Nhập mã món cần cập nhật: ").strip()
        found = False
        
        for drink in menu:
            if drink.code.upper() == code_to_update.upper():
                drink.toggle_available()
                status = "Đang bán" if drink.is_available else "Ngừng bán"
                print(f"\nĐã cập nhật trạng thái món {drink.code}.")
                print(f"Trạng thái hiện tại: {status}")
                found = True
                break
                
        if not found:
            print("Không tìm thấy món có mã này!")

    elif choice == "4":

        print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
        break
        
    else:
        print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 4.")