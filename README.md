# LumioFlasher

*English: [below](#english)*

> **Dành cho:** người tự nạp Lumio cho máy Sunmi của mình và kỹ thuật viên, đại lý lắp đặt cho khách. Cần một máy tính Windows và biết chạy chương trình bằng quyền quản trị; không cần biết lập trình.

LumioFlasher là công cụ Windows để **sao lưu** và **nạp ROM Lumio** vào máy bán hàng Sunmi V1s và Sunmi P1 (4G), biến máy thành bảng điều khiển nhà thông minh cho Home Assistant. Kho này chứa bản phát hành (tệp `.exe`), lộ trình và lịch sử thay đổi của LumioFlasher. **Mã nguồn không công khai.**

Lumio là dự án độc lập, không liên kết với Sunmi.

## Tải về

Bản mới nhất: **0.25.0** (02/01/2027) · [Trang phát hành](../../releases/latest)

| Tệp | Cỡ | SHA-256 |
|---|---|---|
| `LumioFlasher-0.25.0.exe` | 132 951 736 byte (≈ 127 MB) | `df94568d41e598b5a2c3d8f5d63bf4ac2ed952996baf8260e515bf3569d71f5a` |

Kiểm tệp trước khi chạy (PowerShell, trong thư mục chứa tệp):

```powershell
Get-FileHash .\LumioFlasher-0.25.0.exe -Algorithm SHA256
```

Kết quả phải đúng SHA-256 ở trên. Không khớp thì xóa, tải lại, **không chạy**. Tiêu đề cửa sổ phải ghi `Lumio Flasher · 0.25.0 · e7257d7f2 · 2027-01-01`.

**Cập nhật về sau:** từ 0.24.0, Flasher tự báo khi có bản mới và cập nhật ngay trong ứng dụng, có kiểm chữ ký Lumio. Đang dùng 0.23.0 trở về trước thì tải tay một lần.

**Nạp Sunmi P1 (4G):** bản cũ hơn 0.22.1 có thể nạp tiếp khi bước mở khóa chưa trọn, đừng dùng các bản đó. Đọc phần rủi ro ở [Trang phát hành](../../releases/latest) trước khi nạp lần đầu.

**Cảnh báo của Windows:** tệp chưa có chữ ký số của nhà phát hành nên Windows có thể hiện "Windows đã bảo vệ PC của bạn". Chỉ khi SHA-256 đã khớp mới bấm **Thông tin thêm** → **Vẫn chạy**, rồi cho phép quyền quản trị (Flasher cần để cài driver USB).

## Yêu cầu

- Windows 10 hoặc 11 bản 64-bit, quyền quản trị.
- Cáp USB tốt, cắm thẳng vào máy tính (tránh hub).
- Khoảng 2 GB trống cho ROM; 8 GB nếu sao lưu Toàn bộ máy P1.
- Internet nếu muốn Flasher tự tải ROM đã ký từ GitHub; hoặc tải sẵn gói ROM về máy.

## Máy hỗ trợ

| Máy | ROM Lumio | Ghi chú |
|---|---|---|
| Sunmi V1s Ver 1 | [`v1.2.1`](https://github.com/Felix-Nguyen05/lumio-releases/releases/tag/v1.2.1) | Chính thức 1.2.1, chưa nạp thử trên máy thật |
| Sunmi V1s Ver 2 | [`v1.2.1`](https://github.com/Felix-Nguyen05/lumio-releases/releases/tag/v1.2.1) | Chính thức 1.2.1, đã chạy trên một máy thật, thời gian thử ngắn. Có bảng bộ nhớ chip Samsung FN62BB |
| Sunmi P1 (4G) Ver 1 | [`v1.2.1-p1-e1`](https://github.com/Felix-Nguyen05/lumio-releases/releases/tag/v1.2.1-p1-e1) | Chính thức 1.2.1, đã chạy trên một máy thật (lên từ bản trước qua mạng), thời gian thử ngắn. Flasher tự mở khóa bộ nạp khởi động (seccfg) khi cần |
| Sunmi P1 (4G) Ver 2 | [`v1.2.1-p1-h1`](https://github.com/Felix-Nguyen05/lumio-releases/releases/tag/v1.2.1-p1-h1) | Chính thức 1.2.1, chưa nạp thử trên máy thật; 1.0.0 đã nạp trên máy của khách và chạy tốt. Flasher 0.22.3 trở xuống còn ghi "Bản thử": đó là chữ cũ |

Flasher tự nhận đời máy và chỉ hiện các bản ROM **đã ký** hợp với máy đó. ROM và SHA-256: [lumio-releases](https://github.com/Felix-Nguyen05/lumio-releases/releases).

## Flasher làm gì

1. **Kết nối:** màn đầu cho thấy ROM mới nhất của từng đời máy, chưa cần cắm máy. Tắt máy, giữ phím âm lượng, cắm USB theo phim hướng dẫn trên màn (vỏ Lumio V91 hoặc vỏ Sunmi); Flasher cài/kiểm driver, nhận chip, chip nhớ và đời máy.
2. **Sao lưu:** Cần thiết (mọi phân vùng trừ dữ liệu người dùng) hoặc Toàn bộ, vào thư mục bạn chọn. Bỏ qua sao lưu luôn có hộp cảnh báo Hủy / Chấp nhận.
3. **Chọn ROM:** tự động từ GitHub hoặc tệp trên máy tính; kiểm chữ ký và SHA-256 trước khi nạp.
4. **Nạp:** ghi recovery, logo, boot, system, userdata; máy P1 còn khóa thì tự mở khóa (có lưu riêng seccfg gốc).
5. **Kiểm:** đọc lại các phân vùng đã ghi, chờ máy khởi động và báo kết quả.

Hướng dẫn từng bước có phim, chọn đúng ROM và xử lý lỗi: [lumio.felixnguyen.tech/lumioflasher](https://lumio.felixnguyen.tech/lumioflasher/).

## Lộ trình và lịch sử

- [ROADMAP.md](ROADMAP.md): đã làm, đang làm, dự kiến.
- [CHANGELOG.md](CHANGELOG.md): thay đổi từng bản.
- [Các bản cũ](../../releases): 0.16 → 0.20.1, mỗi bản ghi tệp, SHA-256 và lỗi đã biết; bản cũ không còn hỗ trợ, luôn dùng bản mới nhất.

## An toàn

- Luôn sao lưu trước khi nạp lần đầu. Bỏ qua sao lưu là bạn tự chịu rủi ro hỏng máy.
- Không nạp chéo đời máy (ROM V1s lên P1 hoặc ngược lại).
- Nạp ROM xóa toàn bộ ứng dụng và dữ liệu đã cài trên máy.
- Flasher chỉ nạp gói có chữ ký Lumio hợp lệ; khóa ký không bao giờ nằm trong kho này.

## Báo lỗi và góp ý

Gửi qua [trang góp ý](https://felixnguyen.tech/gop-y-lumio/). Bấm **Lưu gói báo lỗi** trong Flasher rồi gửi kèm tệp đó, hoặc gửi nhật ký của lần nạp: `%LOCALAPPDATA%\LumioFlasher\logs\<ngày>.log` (Flasher đã che số serial và địa chỉ MAC). Không gửi mật khẩu hay thông tin cá nhân.

## Giấy phép

Bản phát hành được dùng miễn phí để nạp Lumio lên thiết bị của bạn. Mã nguồn không công khai; không được sửa đổi, dịch ngược hay phân phối lại tệp đã sửa. Bên trong có dùng [mtkclient](https://github.com/bkerler/mtkclient) (GPL-3.0) và Qt for Python (LGPL); xem giấy phép của từng dự án đó.

---

## English

> **For:** people flashing Lumio onto their own Sunmi device, and installers or resellers doing it for customers. You need a Windows PC and to know how to run a program as administrator; no programming needed.

**LumioFlasher** is a Windows tool to **back up** and **flash Lumio ROMs** onto Sunmi V1s and Sunmi P1 (4G) point-of-sale devices, turning them into Home Assistant smart-home panels. This repository holds the releases (`.exe`), roadmap and changelog. **Source code is private.** Lumio is an independent project, not affiliated with Sunmi.

**Download:** latest **0.25.0** (2027-01-02) on the [releases page](../../releases/latest). `LumioFlasher-0.25.0.exe` · 132,951,736 bytes · SHA-256 `df94568d41e598b5a2c3d8f5d63bf4ac2ed952996baf8260e515bf3569d71f5a`. Verify with `Get-FileHash .\LumioFlasher-0.25.0.exe -Algorithm SHA256`; the window title must read `Lumio Flasher · 0.25.0 · e7257d7f2 · 2027-01-01`. The exe has no publisher code signature yet: only after the SHA-256 matches, click **More info** → **Run anyway** in Windows SmartScreen, then allow administrator access.

**Later updates:** from 0.24.0 on, Flasher tells you about a new version and updates itself after checking Lumio's signature. On 0.23.0 or older, download by hand once.

**Sunmi P1 (4G):** versions older than 0.22.1 may go on installing when the unlock is not complete, so do not use them. Read the risk note on the [releases page](../../releases/latest) before the first install.

**Requirements:** Windows 10/11 64-bit, administrator rights, a good USB cable plugged straight into the PC, about 2 GB free (8 GB for a full P1 backup).

**Supported devices:** V1s Ver 1 / Ver 2 (ROM [`v1.2.1`](https://github.com/Felix-Nguyen05/lumio-releases/releases/tag/v1.2.1)), P1 (4G) Ver 1 (ROM [`v1.2.1-p1-e1`](https://github.com/Felix-Nguyen05/lumio-releases/releases/tag/v1.2.1-p1-e1), automatic seccfg bootloader unlock) and P1 (4G) Ver 2 (ROM [`v1.2.1-p1-h1`](https://github.com/Felix-Nguyen05/lumio-releases/releases/tag/v1.2.1-p1-h1)). 1.2.1 is the official release for all four models. It has run on one real V1s Ver 2 and one real P1 (4G) Ver 1 (updated over the network) for a short time; on the V1s Ver 1 and P1 (4G) Ver 2 it has been tested in a virtual machine only. 1.0.0 runs well on a customer's P1 (4G) Ver 2. Read the release notes and back up first. LumioFlasher 0.22.3 and earlier still says "Trial build" for the P1 (4G) Ver 2; that wording is out of date. Use LumioFlasher 0.22.2 or later. ROMs and checksums: [lumio-releases](https://github.com/Felix-Nguyen05/lumio-releases/releases).

**What it does:** show the newest ROM for every model before anything is plugged in → connect, guided by an animation for the Lumio V91 case or the Sunmi case (driver, chip, memory chip, board revision) → back up (Essential or Full, folder of your choice; skipping shows a Cancel / Accept warning) → choose a signed ROM (GitHub or local file) → flash (P1 bootloader unlock when needed, original seccfg kept) → verify and wait for boot.

**Step-by-step guide:** animated steps, the right ROM for each device and troubleshooting at [lumio.felixnguyen.tech/en/lumioflasher](https://lumio.felixnguyen.tech/en/lumioflasher/).

**Roadmap and history:** [ROADMAP.md](ROADMAP.md), [CHANGELOG.md](CHANGELOG.md), [older releases](../../releases) (0.16 → 0.20.1, unsupported; always use the latest).

**Safety:** always back up before the first flash; never flash across device revisions; flashing wipes all apps and data; only packages with a valid Lumio signature are flashed, and signing keys are never in this repository.

**Feedback:** use the [feedback page](https://felixnguyen.tech/en/lumio-feedback/) and attach the file made by **Save error report** in Flasher, or `%LOCALAPPDATA%\LumioFlasher\logs\<date>.log` (serial numbers and MAC addresses are already masked).

**License:** free to use for flashing Lumio onto your devices; source is private; do not modify, reverse-engineer or redistribute modified copies. Bundles [mtkclient](https://github.com/bkerler/mtkclient) (GPL-3.0) and Qt for Python (LGPL); see their licenses.
