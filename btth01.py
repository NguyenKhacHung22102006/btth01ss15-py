inventory_stock = 100
total_revenue = 0
def add_warehouse():
    global inventory_stock
    while True:
        try:
            add_number = int(input("Nhập số lượng sản phẩm muốn thêm: "))
            if add_number > 0:
                inventory_stock += add_number
                print(f"Đã nhập thành công {add_number} sản phẩm")
                print(f"Tổng kho hiện tại: {inventory_stock}")
                break
            else:
                print("Số lượng phải > 0")
        except ValueError:
            print("Vui lòng nhập số hợp lệ")
def sale_product():
    global inventory_stock, total_revenue
    while True:
        try:
            quantity = int(input("Nhập số lượng mua:"))
            price = float(input("Nhập đơn giá:"))
            if quantity<0 or price<0:
                print("phải > 0")
                continue
            if quantity > inventory_stock:
                print(f"không đủ hàng, còn {inventory_stock}")
                return
            subtotal = quantity * price
            discount = 0

            if subtotal >= 1000:
                discount = subtotal * 0.1

            after_discount = subtotal - discount
            vat = after_discount * 0.08
            final_total = after_discount + vat
            
            inventory_stock -= quantity
            total_revenue += final_total
            print("\n--- HÓA ĐƠN ---")
            print(f"Số lượng: {quantity} | Đơn giá: ${price}")
            print(f"Tạm tính: ${subtotal}")
            print(f"Giảm giá: ${discount}")
            print(f"VAT: ${vat}")
            print(f"Tổng tiền: ${final_total}")
            print("Đã bán thành công!")
            break
        except ValueError:
            print("Vui lòng nhập số hợp lệ")
def report():
    print(f"Tồn kho: {inventory_stock}")
    print(f"Doanh thu: ${total_revenue}")
def main():
    while True:
        print("\n===== MENU =====")
        print("1. Nhập hàng")
        print("2. Bán hàng")
        print("3. Xem báo cáo")
        print("4. Thoát")
        choice = input("Chọn: ")
        if choice == "1":
            add_warehouse()
        elif choice == "2":
            sell_product()
        elif choice == "3":
            report()
        elif choice == "4":
            print("Thoát")
            break
        else:
            print("Chọn sai")
main()
    
        
        