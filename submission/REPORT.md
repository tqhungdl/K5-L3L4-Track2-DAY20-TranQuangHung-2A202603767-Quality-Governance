# Báo cáo công bố orders

## R1 · Chất lượng và đối soát

Nguồn số liệu `results/quality.json` (khóa `integration`), `results/integration.json` và `results/gate.json` (`hold.order_diffs`).

Q01 (độ chính xác) có 32/4.054 đơn vị lỗi và Q02 (nhất quán) có 8/2.000, đều dẫn đến `HOLD`. Q03 (đầy đủ) có 9/4.252 lần nhận lỗi và Q04 (hợp lệ) có 27/4.252, đều dẫn đến `QUARANTINE`. Q05 (duy nhất) có 162/4.090 khóa trùng và báo `WARN`, vì Silver có thể khử replay còn xung đột payload đã có cổng riêng. Q06 (kịp thời) có 60/4.252 lần nhận lệch thời gian, đạt 98,59% nên action là `PASS` tại ngưỡng 95%, kèm cảnh báo độ trễ. Nâng Q05 lên `HOLD` sẽ chặn cả lô chỉ có replay, còn nâng action khi Q06 thất bại chỉ chặn lô khi tỷ lệ đạt rơi dưới ngưỡng. Gold đối soát số hàng và số tiền theo cutoff, ngày UTC, vùng và tiền tệ để phát hiện chênh lệch bù trừ giữa nhóm, đồng thời giữ `gold-prev` khi O-1042 bị cộng từ 240.000 VND ở Silver thành 480.000 VND ở ứng viên.

## R2 · Nguồn đối chứng

Nguồn số liệu `results/quarantine.jsonl`, `data/integration/order_events.jsonl` và `data/integration/payments_ledger.csv`.

Biên nhận `orders:0:816` của đơn `O-00141` có `source_seq=2` và bị Q01 cách ly với mã `ACCURACY_MISMATCH`. Dòng 817 của `order_events.jsonl` có số tiền 261.500 VND và trạng thái `paid`, nên qua Q04 vì tiền là số nguyên không âm và trạng thái thuộc miền cho phép. Ledger ghi 261.000 VND cho cùng khóa, chênh 500 VND, nên dữ liệu hợp lệ về kiểu và miền vẫn có thể sai về nghiệp vụ. Hệ thật cần sổ giao dịch thanh toán có thẩm quyền, độc lập với luồng `orders`, với khóa giao dịch hoặc ánh xạ phiên bản để đối soát đúng giao dịch.

## R3 · Hợp đồng và RACI

Nguồn số liệu `results/ci/results.xml`, `results/ci/summary.json` và `contracts/ownership.yaml`.

JUnit ghi `BREAKING_REQUIRES_MAJOR` cho bản 1.5.0 vì đổi tên vừa xóa `status` vừa thêm trường bắt buộc `order_status`. Bản 2.0.0 bị `MISSING_CONSUMER_APPROVAL` khi thiếu phê duyệt và đạt `MIGRATION_VERIFIED` khi đủ phê duyệt khớp version và SHA-256, alias hợp lệ và fixture qua kiểm. Đề xuất dùng 1.5.0 để thêm `order_status` dạng optional, duy trì hai cột đồng giá trị tối thiểu 30 ngày và chỉ xóa `status` ở 2.0.0 sau khi cả ba consumer đã chuyển đổi và duyệt đúng candidate. RACI cho thay đổi gồm A `orders_owner`, R `orders_steward` và `platform_custodian`, C `privacy_officer` cùng các consumer bắt buộc `revenue_dashboard`, `cancel_training_set` và `orders_agent`.

## R4 · Lineage và độ phủ

Nguồn số liệu `results/lineage/deck/events.jsonl`, `results/lineage/deck/impact.json` và `results/lineage/full/impact.json`.

Run `normalize_orders` trong deck có ID `7924f02e-8cad-5692-bb04-7b3993fccb16`. Các facet của sự kiện `COMPLETE` xác nhận đường `bronze.order_events/after.status` → `silver.orders/status` → `serving.orders_agent/order_status`. Ở độ phủ 2/3, tác động từ Bronze đến view đã được xác nhận, còn từ `source.orders/status` chỉ là `POSSIBLE_IMPACT`. Ca full có thêm cặp `START` và `COMPLETE` của `ingest_orders`, với facet trên `COMPLETE` nối nguồn vào Bronze, nên đạt 3/3 và xác nhận đường từ nguồn đến view.

## R5 · Quyền đọc và lưu giữ

Nguồn số liệu `results/audit.jsonl`, `results/access.json`, `results/pii.json` và `docs/LEGAL_NOTES.md`.

`req-01` nhận `ALLOW_REGION`, trả một hàng NORTH sau một truy vấn, còn `req-03` nhận `REGION_DENIED` khi agent NORTH yêu cầu SOUTH và thực hiện 0 SQL. Bộ mẫu công khai ghi 78 span đúng, 0 báo nhầm và 0 bỏ sót. Nhãn hợp đồng vẫn xếp họ tên, email, điện thoại và số định danh vào `restricted` nếu detector bỏ sót, còn `customer_id` cần kiểm soát vì nối được với hồ sơ cá nhân theo Điều 2 khoản 1 Luật 91/2025/QH15 và Điều 3 khoản 1, 7, 11 Nghị định 356/2025/NĐ-CP. View giảm dữ liệu lộ qua giới hạn cột, lọc vùng, che email và che span nhận dạng, nhưng khả năng liên kết từ mã đơn hoặc email đã che vẫn cần kiểm soát theo tiêu chí khử nhận dạng tại Điều 2 khoản 11 của Luật. Đề xuất giới hạn quarantine ở 30 ngày để đối soát và phát lại, xóa an toàn sớm hơn khi đạt mục đích và ghi lý do, người phê duyệt cho ngoại lệ lưu giữ bắt buộc theo nguyên tắc tại Điều 3 khoản 4 và Điều 14 của Luật. [Ghi chú pháp lý](../docs/LEGAL_NOTES.md)
