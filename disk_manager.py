import math  # Import tường minh — chỉ lấy module math


def calculate_disk_blocks(size_bytes: int, block_size: int = 4096) -> int:
    """
    Tính số khối ổ đĩa (block) mà một tệp tin chiếm dụng.

    Dùng math.ceil() để làm tròn LÊN — đúng chuẩn cấp phát bộ nhớ ổ đĩa.
    Ví dụ: tệp 4500 bytes trên block 4096 bytes → ceil(4500/4096) = 2 blocks.

    Fix lỗi code cũ: int(size / block) + 1 luôn cộng thêm 1 dù file vừa khít
    một block (ví dụ 4096 bytes → kết quả sai là 2, đúng phải là 1).

    Args:
        size_bytes (int): Dung lượng tệp tin tính bằng Byte.
        block_size (int): Kích thước mỗi khối phân vùng (mặc định: 4096 = 4KB).

    Returns:
        int: Số khối ổ đĩa bị chiếm dụng.
    """
    return math.ceil(size_bytes / block_size)