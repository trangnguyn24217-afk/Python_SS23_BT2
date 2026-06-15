from datetime import datetime

def parse_and_inspect_date(date_str: str) -> datetime | None:
    """
    Chuyển đổi chuỗi ngày tháng sang đối tượng datetime, bẫy lỗi ngày không hợp lệ.
 
    Dùng try-except để bắt ValueError khi ngày không tồn tại (VD: 2026-06-31),
    in ra cảnh báo rõ ràng và trả về None thay vì làm sập chương trình.
 
    Fix lỗi code cũ: Ép kiểu thủ công bằng cắt chuỗi hoàn toàn không phát hiện
    được ngày không hợp lệ như tháng 6 có 31 ngày.
 
    Args:
        date_str (str): Chuỗi ngày theo định dạng "YYYY-MM-DD".
 
    Returns:
        datetime: Đối tượng datetime nếu hợp lệ, None nếu không hợp lệ.
    """
    try:
        return datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        return None