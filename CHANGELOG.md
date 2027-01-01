# Lịch sử thay đổi LumioFlasher

*English: [below](#english)*

> **Dành cho:** người dùng và kỹ thuật viên muốn biết mỗi bản Flasher thay đổi gì trước khi tải.

Mới nhất ở trên. Chỉ ghi thay đổi người dùng thấy được. Mỗi bản có trang phát hành riêng (tệp, SHA-256, lỗi đã biết) trong [Releases](../../releases). Bản 0.16–0.18 đã gỡ tệp cài đặt vì có lỗ hổng bảo mật đã biết khi chạy bằng quyền quản trị (sửa ở 0.19); bản 0.20.0 là bản thử (pre-release).

## 0.25.0 · 02/01/2027

- **Nạp xong, máy tự khởi động lại.** Khôi phục bản sao lưu xong cũng vậy. Flasher chỉ gửi lệnh khi đã ghi và kiểm đủ mọi phân vùng. Từ bản 0.24.0 trở về trước, Flasher chỉ tắt nguồn máy nên nhiều máy phải bấm nút nguồn.
- Sau một phút mà màn máy còn tối thì Flasher chỉ cách làm: rút cáp, đợi 10 giây rồi cắm lại.
- Máy không gắn pin phải có tụ và NTC thay pin mới lên được.
- Gói tiện ích Home Assistant đi kèm lên bản 0.9.0.
- Đang dùng 0.24.0 thì Flasher tự báo, bấm **Cập nhật ngay** là xong. Đang dùng 0.23.0 trở về trước thì tải tay một lần.
- Lỗi đã biết sau khi cáp chập chờn và các lưu ý khi nạp P1 (4G) vẫn như 0.24.0.
- Ghi chú: đã qua kiểm thử tự động. Phần tự khởi động lại chưa thấy chạy trọn trên máy thật: bản thử đã nạp một máy P1 (4G) Ver 1, ghi và kiểm đạt, máy nhận lệnh khởi động lại, nhưng máy đó chưa có tụ và NTC nên gắn pin vào mới lên tới Lumio. V1s chưa nạp thử bằng bản này.

## 0.24.0 · 01/01/2027

- **Tự báo khi có bản mới:** Flasher xem trên GitHub lúc mở và sáu giờ một lần; muốn xem ngay thì bấm **Kiểm tra bản mới** trong menu.
- **Cập nhật ngay trong ứng dụng:** bấm **Cập nhật ngay**, Flasher tải bản mới, kiểm chữ ký Lumio, mở thử, rồi tự chuyển sang bản mới và xóa tệp cũ. Mất mạng hay tải hỏng thì bản đang dùng vẫn nguyên.
- Không cập nhật trong lúc đang sao lưu, nạp, khôi phục hay cài Home Assistant.
- Đang dùng 0.23.0 trở về trước thì phải tải tay bản này một lần.
- Gói tiện ích Home Assistant đi kèm lên bản 0.8.1.
- Lỗi đã biết sau khi cáp chập chờn và các lưu ý khi nạp P1 (4G) vẫn như 0.23.0.
- Ghi chú: đã qua kiểm thử tự động. Chưa nạp thử bản này trên máy thật.

## 0.23.0 · 01/01/2027

- **Hình máy trong vỏ Lumio V91, dùng chung cho V1s và P1 (4G).** Phim chỉ từng động tác: tháo máy khỏi đế, rút giắc 5 V, tìm phím sau lưng, giữ hai phím + và −, cắm cáp, rồi buông. Phím phải nhấn được khoanh sáng.
- **Biết màn hình máy phải hiện gì ở mỗi bước.** Lúc nạp màn hình máy tối đen là đúng.
- Máy còn vỏ Sunmi vẫn dùng hình cũ: chọn ở dòng **Vỏ máy**, bước Kết nối.
- P1 (4G) được nhắc riêng: phải gắn pin và tắt hẳn máy rồi mới giữ hai phím.
- Thẻ ROM ghi ngày phát hành; số bản, ngày phát và dấu bản thử lấy từ GitHub, giữ được khi mất mạng.
- P1 (4G) Ver 2 không còn bị ghi "Bản thử" và không còn ô xác nhận thừa.
- Gói tiện ích Home Assistant đi kèm lên bản 0.6.0.
- Lỗi đã biết sau khi cáp chập chờn và các lưu ý khi nạp P1 (4G) vẫn như 0.22.3.
- Ghi chú: đã qua kiểm thử tự động. Chưa nạp thử bản này trên máy thật.

## 0.22.3 · 27/12/2026

- **Thấy ngay ROM Lumio mới nhất mà chưa cần cắm máy:** màn đầu ghi số bản và ngày phát cho cả bốn đời máy. Mất mạng thì hiện số đã xem lần trước hoặc báo chưa nối được, rồi tự thử lại. Vừa có ROM mới thì màn này có thể chậm tối đa một giờ; bước Chọn ROM luôn hỏi GitHub.
- **Nhắc sao lưu lên Home Assistant trước khi nạp** nếu máy đang chạy Lumio, vì nạp sẽ xóa các trang và cài đặt.
- Gói V1s từ 1.0.0 mà thiếu phần khôi phục (recovery) thì bị từ chối trước khi ghi vào máy.
- Ô đồng ý nạp ROM bản thử không còn bị khuất khi cửa sổ thấp.
- Gói tiện ích Home Assistant đi kèm lên bản 0.5.20.
- Lỗi đã biết sau khi cáp chập chờn và các lưu ý khi nạp P1 (4G) vẫn như 0.22.2.
- Ghi chú: đã qua kiểm thử tự động và kiểm thử độc lập. Chưa nạp thử bản này trên máy thật.

## 0.22.2 · 24/12/2026

- **Sửa lỗi vẫn báo "Lumio chưa phát hành ROM" dù ROM đã có trên GitHub**, khi Flasher mở từ trước lúc có ROM. Nay mỗi lần bạn quay lại bước Chọn ROM, Flasher tự tìm lại.
- **Mạng có lại thì tự tìm lại:** từng mất mạng hoặc bị GitHub giới hạn lượt tải ở bước Chọn ROM, bạn quay lại bước đó là Flasher tìm lại trên GitHub, không chỉ hiện các bản trên máy tính như trước.
- Bạn đã tự chọn tệp hoặc mở **Trên máy tính** thì Flasher giữ nguyên lựa chọn đó.
- Ngoài hai lỗi trên, bản này giống hệt 0.22.1, kể cả lỗi đã biết sau khi cáp chập chờn và các lưu ý khi nạp P1 (4G).
- Ghi chú: đã qua kiểm thử tự động và kiểm thử độc lập. Chưa nạp thử bản này trên máy thật.

## 0.22.1 · 23/12/2026

Bản này cho người nạp Sunmi P1 (4G). Không đổi gì cho V1s.

- **Nạp lại được máy đã mở khóa** khi chọn bản sao lưu cũ. Bản 0.22.0 luôn dừng ở bước mở khóa trong trường hợp này.
- **Khóa khởi động mở dở thì Flasher dừng**, không ghi tiếp, và báo bạn gửi nhật ký cho Lumio, miễn là thư mục sao lưu của máy đó còn trên máy tính này. Bản cũ có thể nạp tiếp khi bước mở khóa chưa trọn. Khôi phục từ sao lưu cũng kiểm như vậy.
- Hỏi lại trước khi nạp nếu máy chỉ nối ở tốc độ USB 1.1. ROM bản thử có thêm một ô xác nhận riêng.
- Hỗ trợ thêm bộ nhớ của P1 (4G) Ver 2, gồm máy dùng chip nhớ Kingston.
- **Từng đứt cáp ở bước mở khóa khi nạp P1 (4G) bằng bản cũ?** Đừng nạp lại, đừng khôi phục, kể cả bằng bản này. Giữ nguyên thư mục sao lưu và báo Lumio trước.
- Lỗi đã biết: sau một lần cáp chập chờn, Flasher có thể không kết nối lại được với máy. Khi đó hãy dừng và gửi Lumio tệp nhật ký trong ngày.
- Ghi chú: đã qua kiểm thử tự động và Tester. Chưa nạp thử bản này trên máy thật.

## 0.22.0 · 22/12/2026

- **Tải ROM trong lúc sao lưu:** bản Lumio mới nhất tự tải khi máy đang sao lưu, sao lưu xong là nạp được hoặc chỉ chờ phần còn lại.
- **Khung lỗi rõ hơn:** nói máy dừng ở việc gì, phải làm gì tiếp, và có nút làm luôn (Về bước Kết nối, Khôi phục bản sao lưu, Thử lại).
- **Lưu gói báo lỗi:** gom nhật ký đã che và chi tiết lỗi vào một tệp để gửi hỗ trợ.
- **Kiểm tra máy tính** chạy được trước khi cắm máy: Windows, driver USB, cổng USB, ADB, định dạng ổ sao lưu.
- **Báo khi có bản Flasher mới.** Flasher chỉ mở trang tải, không tự cài.
- **Sao lưu và khôi phục:** đổi thư mục vẫn thấy các bản cũ; báo trước khi ổ là FAT32, đường dẫn quá dài hoặc thiếu chỗ; Khôi phục ghi rõ loại bản sao lưu và có trả lại dữ liệu người dùng hay không.
- **Nạp:** màn Nạp nói rõ dữ liệu trên máy sẽ bị xóa; đổi sang máy khác thì bỏ gói dữ liệu khởi tạo của máy trước và từ chối gói không đúng máy; rút cáp thì báo đúng là máy đã mất kết nối.
- Mỗi lỗi có một câu đúng nguyên nhân: gói của đời máy khác, tệp hỏng, lỗi GitHub, ngày giờ máy tính sai.
- Ghi chú: đã qua kiểm thử tự động và kiểm thử độc lập; chưa nạp thử bản này trên máy thật.

## 0.21.3 · 12/12/2026

- **Sửa lỗi "Không xác định được bo mạch của máy"** trên máy có phân vùng proinfo không ghi đời bo: Flasher tự nhận đời máy qua bộ nạp khởi động gốc (lk) của Sunmi, đọc một lần mỗi lần kết nối. proinfo và lk mâu thuẫn thì không tự chọn.
- **Chọn đời máy thủ công** khi vẫn chưa rõ: hộp "Chọn đời máy" chỉ liệt kê đời máy đúng chip (kèm tên mẫu), cảnh báo chọn sai sẽ mất USB/sạc và phải nạp lại qua chế độ BROM. Lựa chọn được nhớ theo máy.
- Thông số thiết bị ghi nguồn nhận đời máy, ví dụ "V1s Ver 2 (nhận qua lk)" hoặc "(chọn thủ công)".

## 0.21.2 · 12/12/2026

- **Sửa lỗi P1 (4G) không đọc được danh sách ROM trên GitHub** (từ 0.20.0 tới 0.21.1 luôn báo "Không kết nối được GitHub (… lỗi chưa lường trước)" rồi chỉ dùng bản trên máy tính). V1s không bị.
- Đời máy chưa có ROM trên GitHub nay báo đúng "Trên GitHub chưa có bản Lumio cho đời máy này", không còn báo nhầm lỗi kết nối.
- P1 (4G) Ver 1 và Ver 2 dùng chung tên model: Flasher không còn đoán đời bo theo tên model (trước có thể coi Ver 1 là Ver 2); nhận cả tên bản phát hành `-p1-h1` cho Ver 2.

## 0.21.1 · 12/12/2026

- **Nạp nhanh hơn:** phân vùng system chỉ ghi phần có dữ liệu thay vì cả phân vùng (ROM P1 0.5.3: khoảng 621/1536 MiB). Ảnh lạ hoặc số liệu không khớp thì tự ghi đủ như cũ; khôi phục từ bản sao lưu luôn ghi đủ.
- **Nạp tiếp sau khi rớt cáp USB:** lần nạp sau chỉ ghi lại phân vùng chưa xong; phân vùng đã ghi và kiểm đạt lần trước (cùng máy, cùng bảng phân vùng, cùng gói) được kiểm lại trên máy rồi mới bỏ qua.
- **Báo cáo kiểm sau khi nạp** ghi đúng phân vùng nào kiểm theo mẫu, phân vùng nào đọc lại đầy đủ; chế độ kiểm đầy đủ (DEV) so với SHA-256 của ảnh đã ký.
- Che số serial trong nhật ký kỹ hơn.
- Ghi chú: phần ghi theo khối và nạp tiếp đã qua kiểm thử độc lập và giả lập; chưa đo thời gian trên máy thật.

## 0.20.1 · 11/12/2026

- **Hỗ trợ Sunmi P1 (4G)** Ver 1 và Ver 2: nhận bo, chọn đúng ROM, đọc bản phát hành P1 trên GitHub.
- **Tự mở khóa bộ nạp khởi động (seccfg)** trên P1 khi máy còn khóa, có thanh tiến trình; khi bỏ qua sao lưu vẫn lưu riêng seccfg gốc.
- Bảng bộ nhớ cho V1s Ver 2 chip Samsung FN62BB (trước không nạp được) và P1 Ver 1 (FN62MB).
- **Chọn thư mục sao lưu**; bỏ qua sao lưu luôn hiện hộp cảnh báo Hủy / Chấp nhận cho mọi máy.
- Không gửi phần trống của userdata/cache qua USB sau khi xóa phân vùng; kiểm system theo mẫu (bản cũ mất khoảng 9 và 17 phút cho hai việc này trên P1).
- Hết treo "Đang nạp" khi rớt cáp USB: dừng sau 120 giây không phản hồi (900 giây khi xóa) và báo lỗi thiết bị rõ ràng.
- Hết báo nhầm "Không kết nối được GitHub" khi Flasher đang bận với máy.
- Kiểm sau nạp so đúng danh sách ứng dụng đã gỡ của từng đời máy; hoạt ảnh khởi động đầy đủ.

## 0.20.0 · 11/12/2026 (bản thử, không phát hành)

Bản thử đầu tiên có P1 (4G). Đã nạp thành công ROM 0.5.3 lên P1 (4G) Ver 1 thật; lộ ra lỗi chậm và treo khi rớt cáp, sửa ở 0.20.1.

## 0.19.1 · 05/12/2026

- Sửa tải ROM kèm userdata từ GitHub (trước luôn hỏng ở bước tải userdata).

## 0.19 · 04/12/2026

- Hoạt ảnh khởi động 3D; xuất/nhập bảng bộ nhớ đã học.
- Chỉ chạy công cụ hệ thống theo đường dẫn đầy đủ, không xóa mù thư mục tạm bằng quyền quản trị.

## 0.18 · 04/12/2026

- Tự học bảng bộ nhớ từ Preloader cho chip nhớ mới; báo rõ mã chip khi chưa hỗ trợ (DRAM_UNSUPPORTED).
- So bố cục phân vùng trước khi ghi; cấm ghi phân vùng khởi động nhạy cảm; sửa cài driver.

## 0.17 · 04/12/2026

- Hai chế độ sao lưu: Cần thiết và Toàn bộ.
- Màn chờ khi mở; gọi đời máy là "V1s Ver 1 / Ver 2"; tự chọn gói ROM theo bo mạch.
- Sửa lỗi mở hai cửa sổ cùng lúc bị treo.

## 0.16 và trước · 03/12/2026

- Màn thông số thiết bị, một chỗ báo lỗi, bảng trạng thái màn kết nối, che dữ liệu riêng trong nhật ký, số bản và commit ở tiêu đề cửa sổ.

---

## English

> **For:** users and installers who want to know what each Flasher version changes before downloading.

Every version has its own release page (file, SHA-256, known issues) under [Releases](../../releases). Installers for 0.16–0.18 were removed because of a known security issue when run as administrator (fixed in 0.19); 0.20.0 is a test build (pre-release).

- **0.25.0 (2027-01-02):** The device restarts by itself after an install or a restore; Flasher sends the restart only when every partition is written and checked. Up to 0.24.0 it only switched the device off, so many devices needed the power button. If the screen is still dark after a minute, Flasher says what to do: unplug, wait 10 seconds and plug in again. Without a battery the board only starts with the capacitor and NTC that replace it. The bundled Home Assistant integration is 0.9.0. On 0.24.0, Flasher tells you about this version: choose **Update now**. On 0.23.0 or older, download it by hand once. The known issue after an unstable cable and the warnings for the P1 (4G) are the same as in 0.24.0. Checked by the automated suite. The restart has not been seen working all the way on a real device: a test build installed Lumio on one P1 (4G) Ver 1, written and checked, and the device took the restart command, but that board had no capacitor or NTC and only reached Lumio once a battery was connected. No V1s has been installed with this version yet.
- **0.24.0 (2027-01-01):** Flasher tells you about a new version by itself (when it opens, every six hours, or from **Check for a new version** in the menu) and updates inside the app: **Update now** downloads it, checks Lumio's signature, test-runs it, switches over and removes the old file; if anything goes wrong the version you have stays as it is. It never updates while backing up, flashing, restoring or setting up Home Assistant. On 0.23.0 or older, download this version by hand once. The bundled Home Assistant integration is 0.8.1. The known issue after an unstable cable and the warnings for the P1 (4G) are the same as in 0.23.0. Checked by the automated suite; not yet used to install on a real device.
- **0.23.0 (2027-01-01):** the device is drawn in the Lumio V91 case, shared by the V1s and the P1 (4G); the animation shows every move (take it off its base, pull the 5 V plug, find the keys on the back, hold + and − together, plug the cable in, let go) with the keys to press ringed, and each step says what the device's own screen shows. A device still in its Sunmi case keeps the earlier pictures: choose it in the **Case** row of the Connect step. The P1 (4G) gets its own reminder: battery fitted and device switched off before you hold the keys. ROM cards show the release date; version, date and trial mark come from GitHub and stay when you are offline. The P1 (4G) Ver 2 is no longer called a trial build and no longer asks for the extra confirmation. The bundled Home Assistant integration is 0.6.0. The known issue after an unstable cable and the warnings for the P1 (4G) are the same as in 0.22.3. Checked by the automated suite; not yet used to install on a real device.
- **0.22.3 (2026-12-27):** the first screen shows the newest Lumio ROM and its release date for all four models with no device plugged in; offline it shows what it saw last time or says it could not check, and retries by itself (right after a new ROM comes out it can be up to an hour behind; the Choose ROM step always asks GitHub). If the device already runs Lumio, Flasher reminds you to back up to Home Assistant first, because installing erases its pages and settings. A V1s package from 1.0.0 on without its recovery part is refused before anything is written. The box that accepts a trial ROM is no longer hidden in a low window. The bundled Home Assistant integration is 0.5.20. The known issue after an unstable cable and the warnings for the P1 (4G) are the same as in 0.22.2. Checked by the automated suite and an independent tester; not yet used to install on a real device.
- **0.22.2 (2026-12-24):** a Flasher window opened before a new ROM came out no longer keeps saying "Lumio has not released a ROM": it looks on GitHub again each time you come back to the Choose ROM step, also after the network was down or GitHub was limiting downloads. A file you picked yourself, or **On this PC**, stays selected. Otherwise the same as 0.22.1, including its known issue after an unstable cable and its warnings for the P1 (4G). Checked by the automated suite and an independent tester; not yet used to install on a real device.
- **0.22.1 (2026-12-23):** for the Sunmi P1 (4G); nothing changes for the V1s. An unlocked device can be installed again with its older backup (0.22.0 always stopped at the unlock); if the boot lock is only partly open, Flasher stops, writes nothing further and asks you to send the log to Lumio, as long as the backup folder of that device is still on this PC, while older versions may go on installing; Restore checks this too; a question before installing over a USB 1.1 link; a separate confirmation box for trial ROMs; support for the memory used in the P1 (4G) Ver 2, including devices with a Kingston chip. **Did the cable drop during the unlock while an older version was installing Lumio on a P1 (4G)?** Do not install again and do not restore, not even with this version; leave the backup folder as it is and contact Lumio first. Known issue: after the cable was unstable once, Flasher may not connect to the device again; if that happens, stop and send that day's log file to Lumio. Checked by the automated suite and an independent tester; not yet used to install on a real device.
- **0.22.0 (2026-12-22):** the newest Lumio release downloads while the device is being backed up; error cards say what was running and offer the next step (back to Connect, restore the backup, retry); **Save error report** collects masked logs and details into one file; **PC check** works before a device is plugged in; a notice when a newer Flasher is out (it only opens the download page); older backups stay listed after the backup folder changes, and FAT32 drives, too long paths and missing space are refused up front; the Flash page states that device data is erased; startup data of another device is dropped or refused; a pulled cable is reported as such; wrong-device packages, damaged files, GitHub errors and a wrong PC clock each get their own message. Checked by automated and independent tests, not yet flashed on a real device.
- **0.21.3 (2026-12-12):** fixed "cannot identify the device board" on units whose proinfo has no board code: the board is read from Sunmi's stock bootloader (lk) image, once per connection, and a proinfo/lk conflict is never auto-resolved; when still unknown, a "Choose device revision" dialog lists only revisions of that chip (with model names) and warns that a wrong pick loses USB/charging until reflashed from BROM; the choice is remembered per device; device specs show where the board came from.
- **0.21.2 (2026-12-12):** fixed P1 (4G) never reading the GitHub ROM list (0.20.0–0.21.1 always said "cannot reach GitHub" and fell back to local packages; V1s unaffected); a device revision with no GitHub ROM now says so instead of a connection error; P1 Ver 1 / Ver 2 share one model name, so the board is no longer guessed from the model, and Ver 2 `-p1-h1` release tags are recognised.
- **0.21.1 (2026-12-12):** system is written as its used blocks only (P1 ROM 0.5.3: ~621 of 1536 MiB; unknown images written in full, restores always full); resume after a USB drop (only unfinished partitions rewritten, finished ones re-checked on the device); post-flash report says which partitions were sampled or read back in full, DEV full check against the signed image's SHA-256; better serial masking. Block-wise writing and resume passed independent and simulated testing; flash times on real hardware not measured yet.
- **0.20.1 (2026-12-11):** Sunmi P1 (4G) Ver 1 / Ver 2 support; automatic seccfg bootloader unlock with progress (original seccfg kept); memory tables for V1s Ver 2 Samsung FN62BB and P1 Ver 1 FN62MB; choose the backup folder; "Skip backup?" Cancel / Accept warning on every device; no empty userdata/cache sent over USB after erase, sampled system check; clean stop when the USB cable drops (120 s, 900 s while erasing); no false "cannot reach GitHub" while busy; per-revision removed-app check; full startup animation.
- **0.20.0 (2026-12-11, test build):** first P1 (4G) build; flashed ROM 0.5.3 onto a real P1 Ver 1; slowness and USB-drop hang fixed in 0.20.1.
- **0.19.1 (2026-12-05):** fixed downloading ROM + userdata from GitHub.
- **0.19 (2026-12-04):** 3D startup animation; export/import learned memory tables; safer system tool use.
- **0.18 (2026-12-04):** learn memory tables from the Preloader, clear DRAM_UNSUPPORTED message; partition layout check; sensitive boot partitions protected; driver fixes.
- **0.17 (2026-12-04):** Essential / Full backup modes; startup screen; "V1s Ver 1 / Ver 2" names; board-aware ROM choice; fixed double-launch hang.
- **0.16 and earlier (2026-12-03):** device specs screen, single error surface, connect status table, log masking, version and commit in the window title.
