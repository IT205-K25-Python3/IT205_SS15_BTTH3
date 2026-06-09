'''
Input User (số lượng, hạng vé) -> Hàm calculate_ticket_price -> Return total_cost (float).total_cost 
-> Hàm process_booking (kết hợp với global variables) -> Cập nhật available_seats, flight_revenue.
'''

available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0
MAX_CAPACITY = 50

def calculate_ticket_price(quantity, ticket_class):

    price_per_seat = BASE_PRICE if ticket_class == 1 else BASE_PRICE * 1.5
    subtotal = price_per_seat * quantity
    total_price = subtotal * 1.05
    return total_price

def process_booking(quantity, total_price):
    global available_seats, flight_revenue
    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
        return False
    available_seats -= quantity
    flight_revenue += total_price
    return True

def process_refund(quantity):
    global available_seats, flight_revenue
    if (available_seats + quantity) > MAX_CAPACITY:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return 0.0
    
    refund_amount = quantity * (BASE_PRICE * 0.8)
    available_seats += quantity
    flight_revenue -= refund_amount
    return refund_amount

def show_flight_status():

    print(f"\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_CAPACITY}")
    print(f"Ghế đã đặt: {MAX_CAPACITY - available_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")

def main():
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay\n2. Hủy vé & Hoàn tiền\n3. Xem tình trạng chuyến bay\n4. Đóng hệ thống")
        print("=============================================")
        choice = input("Chọn chức năng (1-4): ")

        if choice == '1':
            try:
                qty = int(input("Nhập số lượng vé: "))
                t_class = int(input("Chọn hạng vé (1: Economy, 2: Business): "))
                if qty <= 0 or t_class not in [1, 2]: raise ValueError
                
                total = calculate_ticket_price(qty, t_class)
                print(f"-> Xác nhận đặt chỗ:\nSố lượng: {qty} | Hạng: {'Economy' if t_class==1 else 'Business'}")
                print(f"Tạm tính: ${qty * (BASE_PRICE if t_class==1 else BASE_PRICE*1.5):.1f}")
                print(f"Phí dịch vụ (5%): ${total * 0.05:.1f}\nTổng thanh toán: ${total:.1f}")
                
                if process_booking(qty, total):
                    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")
            except ValueError:
                print("Lỗi: Vui lòng nhập số hợp lệ.")

        elif choice == '2':
            try:
                qty = int(input("Nhập số lượng vé muốn hủy: "))
                if qty <= 0: raise ValueError
                refund = process_refund(qty)
                if refund > 0:
                    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund:.1f} (80% giá cơ bản).")
                    print(f"Ghế trống hiện tại: {available_seats}")
            except ValueError:
                print("Lỗi: Số lượng hủy phải là số nguyên dương.")

        elif choice == '3':
            show_flight_status()
        elif choice == '4':
            print("Kết thúc phiên làm việc. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()