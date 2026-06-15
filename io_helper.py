import os  
 
def safe_create_dir(path: str) -> None:
    """
    Tạo thư mục (kể cả thư mục lồng nhau) một cách an toàn.
 
    Dùng os.makedirs() với exist_ok=True — không ném FileExistsError
    dù thư mục đã tồn tại hay chưa. Hỗ trợ tạo cả chuỗi thư mục lồng nhau
    như 'media_vault/2026/video' chỉ trong một lần gọi.
 
    Fix lỗi code cũ: os.mkdir() không hỗ trợ thư mục lồng nhau và
    sập ngay lập tức nếu thư mục đích đã tồn tại.
 
    Args:
        path (str): Đường dẫn thư mục cần tạo (có thể lồng nhau).
    """
    os.makedirs(path, exist_ok=True)