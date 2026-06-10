import unittest
from BTTH import calculate_total_revenue

class TestTicketing(unittest.TestCase):
    def test_revenue_booked_and_cancelled(self):
        """Test Case 1: Danh sách có cả vé Booked và Cancelled -> Hàm phải trả về đúng tổng tiền của vé Booked."""
        ticket_list = [
            {"ticket_id": "T01", "buyer_name": "Nguyen Van A", "price": 500.0, "status": "Booked", "seat": ("A", 1)},
            {"ticket_id": "T02", "buyer_name": "Tran Thi B", "price": 300.0, "status": "Cancelled", "seat": ("B", 5)},
            {"ticket_id": "T03", "buyer_name": "Le Van C", "price": 500.0, "status": "Booked", "seat": ("A", 2)}
        ]
        self.assertEqual(calculate_total_revenue(ticket_list), 1000.0)

    def test_revenue_empty_list(self):
        """Test Case 2: Danh sách trống [] -> Hàm phải trả về 0.0."""
        ticket_list = []
        self.assertEqual(calculate_total_revenue(ticket_list), 0.0)

if __name__ == "__main__":
    unittest.main()
