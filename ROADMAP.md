# Lộ trình LumioFlasher

*English: [below](#english)*

> **Dành cho:** người dùng, kỹ thuật viên và đối tác muốn biết LumioFlasher đã làm được gì, đang làm gì và sắp tới sẽ có gì.

Cập nhật 12/12/2026. Mục "Dự kiến" là kế hoạch, chưa phải cam kết về ngày.

## Đã có (0.16 → 0.21.1)

| Nhóm | Tính năng |
|---|---|
| Máy | Sunmi V1s Ver 1, V1s Ver 2 (kể cả chip Samsung FN62BB); Sunmi P1 (4G) Ver 1; nhận P1 (4G) Ver 2 |
| Kết nối | Tự cài/kiểm driver USB, nhận chip và chip nhớ, tự học bảng bộ nhớ chip mới, so bố cục phân vùng |
| Sao lưu | Cần thiết / Toàn bộ, chọn thư mục, cảnh báo khi bỏ qua, lưu riêng seccfg trước khi mở khóa P1 |
| Nạp | Chỉ gói có chữ ký Lumio; tự tải từ GitHub theo đời máy hoặc dùng tệp trên máy tính; tự mở khóa seccfg trên P1 |
| Tốc độ | Không gửi vùng trống userdata/cache, system chỉ ghi phần có dữ liệu, kiểm system theo mẫu |
| Ổn định | Dừng rõ ràng khi rớt cáp, nạp tiếp phần chưa xong, khóa một phiên bản chạy, không xóa mù tệp bằng quyền quản trị |
| Riêng tư | Che serial, MAC, đường dẫn người dùng trong nhật ký |
| Giao diện | Song ngữ Việt/Anh, màn thông số thiết bị, hoạt ảnh khởi động, số bản và commit ở tiêu đề |

## Đang làm

- **Đo trên máy thật** tốc độ nạp của 0.21.1 (ghi system theo khối, nạp tiếp sau rớt cáp) trên V1s và P1, công bố số đo.
- **ROM Lumio 0.5.4 cho P1 (4G) Ver 1**, kèm gói cập nhật ROM qua mạng (OTA) để máy P1 nhận bản mới từ Home Assistant mà không cần cắm máy tính.

## Dự kiến

| Mục | Mô tả | Trạng thái |
|---|---|---|
| ROM cho P1 (4G) Ver 2 | Dựng và kiểm ROM cho bo Ver 2, Flasher đã nhận máy | Cần máy thật để kiểm |
| Chữ ký số cho exe | Ký Authenticode để Windows không còn cảnh báo SmartScreen | Chờ quyết định mua chứng thư ký mã |
| Tự kiểm bản mới của Flasher | Flasher báo khi có bản mới trên kho này | Kế hoạch |
| Nhật ký gửi góp ý một chạm | Đóng gói nhật ký đã che dữ liệu riêng để gửi kèm góp ý | Kế hoạch |
| Thêm dòng máy | Nghiên cứu máy POS khác (chip MediaTek) sau khi có bản dump và kiểm an toàn | Nghiên cứu |

## Nguyên tắc không đổi

- Chỉ nạp gói có chữ ký Lumio; không bao giờ nạp gói lạ.
- Luôn cho sao lưu trước; bỏ qua phải xác nhận rõ ràng.
- Không nạp chéo đời máy.
- Không thu thập dữ liệu riêng; nhật ký luôn được che trước khi lưu.

---

## English

> **For:** users, installers and partners who want to know what LumioFlasher does today, what is in progress and what comes next.

Updated 2026-12-12. "Planned" items are plans, not dated commitments.

**Available (0.16 → 0.21.1):** Sunmi V1s Ver 1 / Ver 2 (incl. Samsung FN62BB), Sunmi P1 (4G) Ver 1, P1 (4G) Ver 2 detection; USB driver install/check, chip and memory-chip detection, learning new memory tables, partition layout check; Essential / Full backup, backup folder choice, skip-backup warning, original seccfg kept before a P1 unlock; signed packages only, from GitHub per device revision or local files, automatic P1 seccfg unlock; no empty userdata/cache over USB, system written as used blocks, sampled system check; clean stop on USB drop, resume of unfinished partitions, single-instance lock; serial/MAC/user-path masking in logs; Vietnamese/English UI, device specs screen, startup animation, version and commit in the title.

**In progress:** real-hardware flash timings for 0.21.1 on V1s and P1; Lumio ROM 0.5.4 for P1 (4G) Ver 1 with an over-the-air ROM update package served through Home Assistant.

**Planned:** ROM for P1 (4G) Ver 2 (needs hardware testing); Authenticode signing to remove the SmartScreen warning (pending a code-signing certificate decision); Flasher update notice from this repository; one-click masked log bundle for feedback; more MediaTek POS models after a dump and safety review (research).

**Constant principles:** signed packages only; backup always offered and skipping must be confirmed; never flash across device revisions; no personal data collected, logs masked before saving.
