# Nmap Unleashed Rebuild - AI Development Workflow

> Workflow chuẩn dành cho Gemini CLI, Codex CLI, OpenCode và các AI Coding Agent khác.

---

# 1. Mục tiêu dự án

Xây dựng một công cụ thay thế Nmap-Unleashed với các khả năng:

* Tương thích cú pháp Nmap gốc
* Multi-process scanning
* Dashboard CLI thời gian thực
* Quản lý target linh hoạt
* Preset scan
* Theo dõi lưu lượng mạng
* Tor anonymization
* Merge XML/HTML report
* Logging tập trung
* State persistence
* Crash recovery
* Packaging thành CLI tool

---

# 2. Nguyên tắc phát triển

## Quy tắc bắt buộc

1. Chỉ thực hiện 1 phase tại một thời điểm.
2. Không được bỏ qua test.
3. Không được sửa phase đã hoàn thành nếu không có bug report.
4. Mỗi phase phải cập nhật state.
5. Mọi thay đổi phải có tài liệu.
6. Không được sinh code cho phase tiếp theo.

---

# 3. Kiến trúc thư mục

```text
nmap_unleashed/

├── src/
│   └── nmap_unleashed/
│
├── tests/
│
├── docs/
│
├── state/
│
├── reports/
│
├── logs/
│
├── config/
│
├── pyproject.toml
│
└── README.md
```

---

# 4. Functional Requirements

## FR-01 Core Nmap Compatibility

* Hỗ trợ gần như toàn bộ tham số Nmap
* Forward unknown arguments trực tiếp cho Nmap

Ví dụ:

```bash
nu -sV 192.168.1.1
nu -A target.com
nu --script vuln target.txt
```

---

## FR-02 Multi Process Scanning

Mặc định:

```bash
--threads 4
```

Cho phép:

```bash
--threads 8
```

Mỗi worker xử lý một target hoặc một nhóm target.

---

## FR-03 Dashboard CLI

Hiển thị:

```text
Running
Queued
Completed
```

Yêu cầu:

* Live update
* Progress bar
* Timer
* Status color

Khuyến nghị:

```python
rich
textual
```

---

## FR-04 Network Monitor

Theo dõi:

* Upload KB/s
* Download KB/s

Ví dụ:

```bash
--net-warning 1000
```

Nếu vượt ngưỡng:

* Dashboard cảnh báo đỏ
* Ghi log

---

## FR-05 Timeout Protection

Ví dụ:

```bash
--kill-threshold 30
```

Nếu scan chạy quá 30 phút:

```python
process.terminate()
```

---

## FR-06 Target Loader

Nguồn target:

### IP

```text
192.168.1.1
```

### CIDR

```text
10.0.0.0/24
```

### Domain

```text
example.com
```

### File

```bash
targets.txt
```

---

## FR-07 Presets

Ví dụ:

```bash
--preset fast
```

tương đương

```text
-F -sV
```

Ví dụ:

```bash
--preset intense
```

tương đương

```text
-p- -A
```

Lưu trong:

```text
~/.config/nu/presets.json
```

---

## FR-08 Report Merge

Đầu vào:

```text
scan1.xml
scan2.xml
scan3.xml
```

Đầu ra:

```text
reports/scans.xml
reports/scans.html
```

---

## FR-09 Logging

File:

```text
logs/dashboard.txt
```

Ghi:

* Start
* Finish
* Error
* Warning
* Timeout
* Network alert

---

## FR-10 Tor Mode

Ví dụ:

```bash
nu --tor target.com
```

Thực hiện:

* Kiểm tra Tor
* Kiểm tra Proxychains
* Khởi động Tor nếu cần

---

## FR-11 Proxychains Integration

Lệnh thực thi:

```bash
proxychains4 -q nmap ...
```

---

## FR-12 DNS Leak Prevention

Đảm bảo:

```text
proxy_dns
```

được bật trong:

```text
/etc/proxychains4.conf
```

---

## FR-13 Less Noisy Mode

Khi bật:

```bash
--tor
```

Mặc định thêm:

```text
-T2
```

Khuyến nghị:

```text
-sS
```

Tránh:

```text
-A
```

Trừ khi:

```bash
--no-safe
```

---

# 5. Development Phases

## Phase 1

Core Foundation

Deliverables:

* pyproject.toml
* logging framework
* configuration framework
* CLI skeleton

---

## Phase 2

Target Loader

Deliverables:

* target.py
* validation
* CIDR expansion

FR:

```text
FR-06
```

---

## Phase 3

Scanner Engine

Deliverables:

* scanner.py
* process pool
* worker management

FR:

```text
FR-01
FR-02
```

---

## Phase 4

Dashboard

Deliverables:

* dashboard.py
* live updates

FR:

```text
FR-03
```

---

## Phase 5

Network Monitor

Deliverables:

* net_monitor.py

FR:

```text
FR-04
```

---

## Phase 6

Preset System

Deliverables:

* presets.py

FR:

```text
FR-07
```

---

## Phase 7

Report Merge

Deliverables:

* merger.py

FR:

```text
FR-08
```

---

## Phase 8

Logging

Deliverables:

* logger.py

FR:

```text
FR-09
```

---

## Phase 9

Tor Manager

Deliverables:

* tor_manager.py

FR:

```text
FR-10
FR-11
FR-12
FR-13
```

---

## Phase 10

State Persistence

Deliverables:

* state_manager.py
* checkpoint system

---

## Phase 11

Packaging

Deliverables:

* CLI build
* wheel package
* installer

---

## Phase 12

QA

Deliverables:

* E2E testing
* load testing
* documentation review

---

# 6. State Management

Mỗi phase phải sinh file:

```text
state/phase_X.json
```

Ví dụ:

```json
{
  "phase": 3,
  "name": "Scanner Engine",
  "status": "completed",
  "tests": "passed",
  "coverage": 87,
  "review": "approved",
  "timestamp": "2026-05-31T10:00:00Z"
}
```

---

# 7. Crash Recovery Workflow

Khi khởi động:

```text
1. Read state folder
2. Find latest completed phase
3. Resume next phase
4. Continue development
```

Không được:

```text
Restart entire project
```

---

# 8. Testing Requirements

## Unit Test

Framework:

```python
pytest
```

Coverage:

```text
>= 80%
```

---

## Static Analysis

```bash
ruff check .
```

```bash
black --check .
```

```bash
mypy .
```

```bash
bandit -r .
```

```bash
pip-audit
```

---

# 9. Definition Of Done

Một phase chỉ được đánh dấu Completed khi:

* Feature hoàn thành
* Unit Test pass
* Integration Test pass
* Documentation cập nhật
* State file cập nhật
* Review checklist pass

---

# 10. Final Deliverables

Executable:

```bash
nu
```

Ví dụ:

```bash
nu 192.168.1.1

nu -sV target.com

nu --threads 8 targets.txt

nu --tor --preset fast targets.txt
```

Artifacts:

```text
reports/scans.xml

reports/scans.html

logs/dashboard.txt
```

---

# 11. AI Agent Workflow

## Bước 1

Đọc:

```text
state/
```

---

## Bước 2

Xác định phase hiện tại.

---

## Bước 3

Chỉ triển khai phase đó.

---

## Bước 4

Tạo:

```text
tests/
```

---

## Bước 5

Chạy test.

---

## Bước 6

Cập nhật:

```text
docs/
```

---

## Bước 7

Ghi:

```text
state/phase_x.json
```

---

## Bước 8

Dừng và chờ phase tiếp theo.

Không được tự động sinh code cho phase kế tiếp.
