# Nmap Unleashed

Nmap Unleashed là một trình bao bọc (wrapper) Nmap đa tiến trình (multi-process) hiệu suất cao, được thiết kế để tự động hóa, tăng tốc và quản lý các tác vụ quét mạng phức tạp. Công cụ này cung cấp một giao diện CLI mạnh mẽ, hỗ trợ các cấu hình quét (presets), hợp nhất báo cáo, và phân tích thời gian thực.

---

## 🚀 Tính năng chính

*   **Đa tiến trình (Multi-processing):** Tận dụng tối đa tài nguyên CPU để quét nhiều mục tiêu song song.
*   **Hệ thống Preset:** Định nghĩa sẵn các cấu hình quét phức tạp (fast, stealth, service scan...) để sử dụng nhanh chóng.
*   **Hợp nhất báo cáo (Report Merging):** Tự động tổng hợp nhiều báo cáo Nmap XML thành một báo cáo duy nhất.
*   **Quản lý Logging:** Hệ thống logging bất đồng bộ, hiệu suất cao, an toàn với tiến trình.
*   **Giao diện Dashboard:** Hỗ trợ dashboard tương tác thời gian thực để theo dõi tiến trình quét (yêu cầu cài đặt tùy chọn).
*   **Hỗ trợ Proxychains:** Tích hợp quét qua Tor/Proxy một cách dễ dàng.

---

## 📦 Cài đặt

### Yêu cầu
*   Python 3.10+
*   `nmap` đã được cài đặt trên hệ thống và có trong `PATH`.

### Cài đặt từ tệp Wheel
```bash
pip install nmap_unleashed-0.1.0-py3-none-any.whl
```

---

## 💻 Hướng dẫn sử dụng

### 1. Quét mục tiêu (`scan`)
Đây là chức năng cốt lõi của công cụ.

```bash
# Quét một IP đơn
nu scan 192.168.1.1

# Quét một dải mạng với 4 tiến trình song song, sử dụng preset 'fast'
nu scan 192.168.1.0/24 --threads 4 --preset fast

# Quét danh sách mục tiêu từ tệp tin
nu scan -f targets.txt -o results.xml
```

**Các tùy chọn chính:**
*   `--threads`: Số tiến trình song song (mặc định: 1).
*   `--preset`: Sử dụng cấu hình có sẵn (xem `nu preset list`).
*   `--tor`: Tự động sử dụng `proxychains` để ẩn danh.
*   `-o, --output`: Đường dẫn tệp XML xuất ra.
*   `--dashboard`: Kích hoạt dashboard thời gian thực (nếu đã cài đặt).

### 2. Quản lý Preset (`preset`)
Preset giúp bạn không phải nhớ các tham số Nmap phức tạp.

```bash
# Liệt kê tất cả preset hiện có
nu preset list

# Thêm một preset mới
nu preset create my-scan -a "-p 80,443 -sV"

# Xóa một preset
nu preset delete my-scan
```

### 3. Giao diện Dashboard (TUI)
Theo dõi tiến trình quét theo thời gian thực với giao diện tương tác.

```bash
# Chạy Dashboard độc lập
nu dashboard

# Chạy Dashboard kèm với quét
nu scan 192.168.1.0/24 --dashboard
```

### 4. Hợp nhất báo cáo (`merge`)
Hợp nhất nhiều tệp báo cáo Nmap XML thành một tệp duy nhất để phân tích.

```bash
nu merge scan1.xml scan2.xml scan3.xml -o full_report.xml
```

---

## 🛠 Command Reference

| Lệnh | Chức năng |
| :--- | :--- |
| `nu scan` | Chạy Nmap scan với cấu hình tùy chỉnh. |
| `nu dashboard` | Khởi động giao diện Dashboard tương tác. |
| `nu merge` | Hợp nhất các tệp báo cáo XML. |
| `nu preset list` | Liệt kê các preset quét hiện có. |
| `nu preset create` | Tạo mới một preset. |
| `nu preset delete` | Xóa một preset đã tạo. |
| `--help` | Hiển thị trợ giúp cho từng lệnh. |

---

## ⚠️ Lưu ý quan trọng
*   **Quyền hạn:** Việc quét mạng có thể yêu cầu quyền `root`/`sudo` để sử dụng các kỹ thuật quét đặc biệt của Nmap (như SYN scan).
*   **Đạo đức:** Chỉ thực hiện quét trên các mục tiêu mà bạn có quyền kiểm tra.

---

## 📝 Tài liệu bổ sung
*   Kiểm tra `FINAL_RELEASE_GATE.md` để xem báo cáo kiểm định chất lượng cuối cùng.
*   Kiểm tra `RELEASE_READINESS.md` để biết thêm về trạng thái phát hành.
