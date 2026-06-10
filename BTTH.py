import logging
import sys

def check_ticket_exists(tickets, ticket_id):
    """
    Kiểm tra vé có tồn tại trong hệ thống hay không dựa vào ticket_id.
    
    Args:
        tickets (list): Danh sách các dictionary chứa thông tin vé.
        ticket_id (str): Mã vé cần kiểm tra.
        
    Returns:
        dict/bool: Trả về dictionary của vé nếu tìm thấy, ngược lại trả về False.
    """
    for ticket in tickets:
        if ticket.get('ticket_id') == ticket_id:
            return ticket
    return False

def input_format_float(message):
    """
    Nhập giá trị số thực từ người dùng và kiểm tra tính hợp lệ.
    
    Giá trị nhập vào phải là số thực lớn hơn 0.
    
    Args:
        message (str): Thông điệp hiển thị yêu cầu nhập liệu.
        
    Returns:    
        float: Giá trị số thực hợp lệ.
    """
    while True:
        try:
            val_str = input(message).strip()
            value = float(val_str)
            if value <= 0:
                print("Giá vé phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            return value
        except ValueError:
            print("Giá vé phải là số. Vui lòng nhập lại.")
            logging.warning("Invalid price input while booking ticket")

def input_format_int(message):
    """
    Nhập giá trị số nguyên từ người dùng và kiểm tra tính hợp lệ.
    
    Giá trị nhập vào phải là số nguyên lớn hơn 0.
    
    Args:
        message (str): Thông điệp hiển thị yêu cầu nhập liệu.
        
    Returns:
        int: Giá trị số nguyên hợp lệ.
    """
    while True:
        try:
            val_str = input(message).strip()
            value = int(val_str)
            if value <= 0:
                print("Số ghế phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            return value
        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")
            logging.warning("Invalid seat input while booking ticket")

def book_ticket(tickets):
    """
    Thực hiện đặt vé mới và thêm vào cơ sở dữ liệu vé.
    
    Args:
        tickets (list): Danh sách các vé hiện tại.
    """
    print("\n--- ĐẶT VÉ MỚI ---")
    ticket_id = input("Nhập mã vé: ").strip().upper()
    if not ticket_id:
        print("Lỗi: Mã vé không được để trống.")
        return

    if check_ticket_exists(tickets, ticket_id):
        print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
        logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
        return
    
    buyer_name = input("Nhập tên khách hàng: ").strip()
    if not buyer_name:
        print("Lỗi: Tên khách hàng không được để trống.")
        return
        
    price = input_format_float("Nhập giá vé: ")
    ticket_zone = input("Nhập khu vực ghế: ").strip()
    seat_quantity = input_format_int("Nhập số ghế: ")
    
    seat = (ticket_zone, seat_quantity)
    new_ticket = {
        "ticket_id": ticket_id, 
        "buyer_name": buyer_name, 
        "price": price, 
        "status": "Booked", 
        "seat": seat
    }
    tickets.append(new_ticket)
    print(f"Thành công: Đã đặt vé {ticket_id} cho khách hàng {buyer_name}.")
    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")

def display_tickets(tickets):
    """
    Hiển thị danh sách vé dưới dạng bảng.
    
    Args:
        tickets (list): Danh sách các vé hiện tại.
    """
    if not tickets:
        print("Hiện chưa có vé nào trong hệ thống.")
        return 
    
    print("\n--- DANH SÁCH VÉ ---")
    print(f"{'Mã Vé':<5} | {'Tên Khách Hàng':<16} | {'Giá Vé':<7} | {'Chỗ Ngồi':<8} | {'Trạng Thái'}")
    print("-" * 59)
    
    has_error = False
    for ticket in tickets:
        try:
            ticket_id = ticket['ticket_id']
            buyer_name = ticket['buyer_name']
            price = ticket['price']
            status = ticket['status']
            seat = ticket['seat']
            
            # Format chỗ ngồi
            seat_str = f"{seat[0]}-{seat[1]}"
            
            # Đánh dấu trạng thái hủy
            status_display = status
            if status == "Cancelled":
                status_display += " [ĐÃ HỦY]"
                
            print(f"{ticket_id:<5} | {buyer_name:<16} | {price:<7} | {seat_str:<8} | {status_display}")
        except KeyError as error:
            has_error = True
            missing_key = error.args[0]
            print("Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
            logging.error(f"Missing key while displaying ticket: '{missing_key}'")
            
    if not has_error:
        logging.info("User viewed ticket list.")

def change_seat(tickets):
    """
    Thay đổi chỗ ngồi của một vé đã tồn tại.
    
    Args:
        tickets (list): Danh sách các vé hiện tại.
    """
    print("\n--- ĐỔI CHỖ NGỒI ---")
    ticket_id = input("Nhập mã vé cần đổi chỗ: ").strip().upper()
    ticket = check_ticket_exists(tickets, ticket_id)
    if not ticket:
        print(f"Không tìm thấy vé mang mã {ticket_id}.")
        logging.warning(f"Change seat failed - Ticket {ticket_id} not found")
        return
    
    seat_zone = input("Nhập khu vực ghế mới: ").strip()
    seat_quantity = input_format_int("Nhập số ghế mới: ")
    seat = (seat_zone, seat_quantity)
    ticket['seat'] = seat
    print(f"Thành công: Đã đổi chỗ vé {ticket_id} sang {seat_zone}-{seat_quantity}.")
    logging.info(f"Seat changed for ticket {ticket_id} to {seat_zone}-{seat_quantity}")

def cancel_ticket(tickets):
    """
    Hủy vé (chuyển trạng thái sang 'Cancelled').
    
    Args:
        tickets (list): Danh sách các vé hiện tại.
    """
    print("\n--- HỦY VÉ ---")
    ticket_id = input("Nhập mã vé cần hủy: ").strip().upper()
    ticket = check_ticket_exists(tickets, ticket_id)
    if not ticket:
        print(f"Không tìm thấy vé mang mã {ticket_id}.")
        logging.warning(f"Cancel ticket failed - Ticket {ticket_id} not found")
        return
        
    if ticket.get('status') == "Cancelled":
        print(f"Vé {ticket_id} đã ở trạng thái Cancelled trước đó.")
        return
        
    ticket['status'] = "Cancelled"
    print(f"Thành công: Vé {ticket_id} đã được hủy.")
    logging.warning(f"Ticket {ticket_id} has been cancelled.")

def calculate_total_revenue(ticket_list):
    """
    Hàm phụ trợ tính tổng doanh thu của các vé hợp lệ (status != 'Cancelled').
    
    Args:
        ticket_list (list): Danh sách các vé.
        
    Returns:
        float: Tổng doanh thu của các vé không bị hủy.
        
    Raises:
        KeyError: Nếu bất kỳ vé nào thiếu trường 'price' hoặc 'status'.
    """
    total = 0.0
    for ticket in ticket_list:
        # Nếu thiếu các key, sẽ tự động gây ra KeyError
        status = ticket['status']
        price = ticket['price']
        if status != "Cancelled":
            total += float(price)
    return total

def calculate_revenue(tickets):
    """
    Tính toán và báo cáo doanh thu vé.
    
    Args:
        tickets (list): Danh sách các vé hiện tại.
    """
    print("\n--- BÁO CÁO DOANH THU ---")
    total_booked = 0
    total_cancelled = 0
    for ticket in tickets:
        if ticket.get('status') == 'Cancelled':
            total_cancelled += 1
        else:
            total_booked += 1
            
    try:
        total_revenue = calculate_total_revenue(tickets)
        print(f"Tổng số vé đã đặt: {total_booked}")
        print(f"Tổng số vé đã hủy: {total_cancelled}")
        print(f"Tổng doanh thu hợp lệ: {total_revenue}")
        logging.info(f"Revenue report generated. Total: {total_revenue}")
    except KeyError as e:
        missing_key = e.args[0]
        print("Lỗi: Một vé đang bị thiếu dữ liệu doanh thu.")
        print("Tổng doanh thu hợp lệ: 0.0")
        logging.error(f"Missing key while calculating revenue: '{missing_key}'")

def main():
    logging.basicConfig(
        filename="arena_tickets.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8"
    )
    
    ticket_db = [
        {"ticket_id": "T01", "buyer_name": "Nguyen Van A", "price": 500.0, "status": "Booked", "seat": ("A", 1)},
        {"ticket_id": "T02", "buyer_name": "Tran Thi B", "price": 300.0, "status": "Cancelled", "seat": ("B", 5)},
        {"ticket_id": "T03", "buyer_name": "Le Van C", "price": 500.0, "status": "Booked", "seat": ("A", 2)}
    ]
    
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===")
        print("1. Xem danh sách vé đã bán")
        print("2. Đặt vé mới")
        print("3. Đổi chỗ ngồi (Cập nhật vé)")
        print("4. Hủy vé")
        print("5. Báo cáo doanh thu")
        print("6. Thoát chương trình")
        print("========================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == "1":
            display_tickets(ticket_db)
        elif choice == "2":
            book_ticket(ticket_db)
        elif choice == "3":
            change_seat(ticket_db)
        elif choice == "4":
            cancel_ticket(ticket_db)
        elif choice == "5":
            calculate_revenue(ticket_db)
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý vé Rikkei Esports.")
            logging.info("Ticket management system closed.")
            sys.exit()
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1-6.")

if __name__ == "__main__":
    main()
