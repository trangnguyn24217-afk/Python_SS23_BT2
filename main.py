from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

VAULT_ROOT = "media_vault"
VIDEO_EXTENSIONS = {".mp4", ".mov", ".avi", ".mkv"}
AUDIO_EXTENSIONS = {".mp3", ".aac", ".wav", ".flac"}
 

raw_files = [
    {"filename": "pod_ep1.mp3",        "size_bytes": 4500,   "duration_sec": 180, "upload_at": "2026-06-10"},
    {"filename": "movie_trailer.mp4",  "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"},  # Ngày không tồn tại
    {"filename": "clip_short.mp4",     "size_bytes": 8200,   "duration_sec": 15,  "upload_at": "2026-05-15"},
]
 
print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... ", end="")
safe_create_dir(f"{VAULT_ROOT}/audio")
safe_create_dir(f"{VAULT_ROOT}/video")
print("Hoàn tất.")
print("-" * 75)
 
success_count = 0
total_count = len(raw_files)
 
for file_info in raw_files:
    filename: str = file_info["filename"]
    size_bytes: int = file_info["size_bytes"]
    upload_date_str: str = file_info["upload_at"]
 
    print(f"[TỆP TIN: {filename}]")
 
    # Bước 1: Xác thực ngày tải lên
    upload_date = parse_and_inspect_date(upload_date_str)
    if upload_date is None:
        print(f" + Trạng thái phân loại: 🔴 THẤT BẠI "
              f"(Lỗi: Định dạng ngày upload '{upload_date_str}' không tồn tại)")
        print()
        continue  # Bỏ qua tệp lỗi, xử lý tệp tiếp theo
 
    # Bước 2: Xác định định dạng tệp (video / audio)
    file_extension = "." + filename.rsplit(".", 1)[-1].lower()
    if file_extension in VIDEO_EXTENSIONS:
        media_type = "video"
    elif file_extension in AUDIO_EXTENSIONS:
        media_type = "audio"
    else:
        media_type = "unknown"

    disk_blocks = calculate_disk_blocks(size_bytes)
 
    print(f" + Dung lượng thực tế: {size_bytes:,} Bytes")
    print(f" + Số khối phân vùng (4KB Block): {disk_blocks} Blocks")
 
    if media_type in ("video", "audio"):
        destination = f"{VAULT_ROOT}/{media_type}"
        safe_create_dir(destination)
        print(f" + Trạng thái phân loại: 🟢 HỢP LỆ (Lưu trữ vào thư mục '{media_type}')")
        success_count += 1
    else:
        print(f" + Trạng thái phân loại: 🟡 KHÔNG RÕ (Định dạng '{file_extension}' chưa hỗ trợ)")
 
    print()
 
print("=" * 56)
print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{total_count} tệp tin thành công. Hệ thống ổn định.")