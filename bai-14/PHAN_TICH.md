# Phân tích và thiết kế: tải trọng xe nhỏ nhất

Máy đo: Python 3.14.10, 13th Gen Intel Core i5-13420H, Linux x86_64, 23 GB RAM. Mọi số trong mục 4, 5, 6 lấy từ chạy thật trên máy này.

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `trips_needed` | `weights`: list số nguyên khối lượng theo thứ tự băng chuyền (không đảo), `capacity`: số nguyên tải trọng kg; giả định mọi kiện không nặng hơn `capacity` | Số nguyên dương = số chuyến: xếp lần lượt, kiện tiếp theo làm vượt tải trọng thì sang chuyến mới. `trips_needed(W, 49)` = 3 | Không kiểm tra dữ liệu — đây là hàm mô phỏng thuần. Nếu bị gọi với `capacity` nhỏ hơn kiện nặng nhất thì kết quả mất nghĩa: `trips_needed(W, 29)` trả 5, trong khi thực tế không xếp được. Bẫy 1 tránh việc này bằng cách đặt `lo = max(weights)` |
| `min_capacity` | `weights`: list số nguyên, `max_trips`: số nguyên số chuyến cho phép | Tuple `(tải trọng nhỏ nhất, số lần gọi trips_needed)`. `min_capacity(W, 3)` = `(49, 7)`; `min_capacity(W, 1)` = `(108, 7)` | Bẫy 4, theo đúng thứ tự: `[]` → `"Không có kiện"`; `max_trips <= 0` → `"Số chuyến không hợp lệ: 0"`; kiện ≤ 0 → `"Khối lượng không hợp lệ: 0"`. Bẫy 3: `max_trips >= len(weights)` → `(max(weights), …)` = `(30, 6)` với `W`. Bẫy 2: kết quả `c` luôn chở hết, còn `c - 1` thì không (`len(plan(W, 48))` = 4) |
| `plan` | `weights`: list số nguyên, `capacity`: số nguyên | List các chuyến, mỗi chuyến là list khối lượng theo thứ tự xếp; tổng mỗi chuyến không vượt tải trọng. `plan(W, 49)` = `[[12, 7, 30], [8, 15, 22], [5, 9]]` | `weights` rỗng → `[]`. `len(plan(weights, c))` đúng bằng `trips_needed(weights, c)`; với `c = 48` trả 4 chuyến, in ra cho nhân viên kho thấy ngay xe 48 kg thiếu |

## 2. Vì sao tìm nhị phân được

Tăng tải trọng không bao giờ làm tăng số chuyến: với `c1 < c2`, chạy song song hai cách xếp, ở mỗi bước xe `c2` chưa đầy thì xe `c1` cũng chưa đầy, nên số lần khởi hành của `c2` không nhiều hơn `c1`. Điều kiện "`trips_needed(weights, c) <= max_trips"` vì thế đơn điệu theo `c`: sai ở tải trọng nhỏ, đúng ở tải trọng lớn, và chỉ đổi một lần. Tải trọng cần tìm chính là **vị trí đầu tiên điều kiện đúng** — giống ý tưởng vị trí chèn của Lesson 04, chỉ khác phần tử tại `mid` được *tính* bằng một lần mô phỏng xếp kiện thay vì đọc từ list.

Bảng `trips_needed(W, c)` với `W = [12, 7, 30, 8, 15, 22, 5, 9]` (chạy thật):

| Tải trọng c | trips_needed |
|---|---|
| 30 | 5 |
| 40 | 4 |
| 48 | 4 |
| 49 | 3 |
| 60 | 2 |
| 108 | 1 |

Dãy số chuyến 5, 4, 4, 3, 2, 1 không tăng, khớp lập luận ở trên. Quét toàn bộ đoạn `[30, 108]` (79 giá trị, chỉ để kiểm chứng) cho thấy điều kiện luôn đơn điệu và các mức đổi số chuyến là: `c=30` → 5 chuyến, `c=36` → 4, `c=49` → 3, `c=57` → 2, `c=108` → 1. Với `max_trips = 3`, dãy điều kiện là *sai* trên 30–48 và *đúng* từ 49 trở lên, nên đáp án 49 nằm ngay ranh giới — đúng là vị trí đầu tiên điều kiện đúng.

## 3. Giải thuật, câu bất biến và lưu đồ

**`trips_needed`** — B1 khởi tạo `so_chuyen = 1`, `dang_chuyen = 0`; B2 duyệt từng kiện theo thứ tự list; B3 nếu `dang_chuyen + kho_luong > capacity` thì mở chuyến mới (`so_chuyen += 1`, `dang_chuyen = kho_luong`), ngược lại chất thêm (`dang_chuyen += kho_luong`); B4 trả `so_chuyen`.

**`min_capacity`** — B1 kiểm tra `weights` rỗng → `"Không có kiện"`; B2 kiểm tra `max_trips <= 0` → `"Số chuyến không hợp lệ: …"`; B3 duyệt tìm kiện đầu tiên ≤ 0 → `"Khối lượng không hợp lệ: …"`; B4 đặt `lo = max(weights)`, `hi = sum(weights)`, `tai_trong = hi` (luôn chở hết trong 1 chuyến nên luôn tồn tại đáp án), `so_lan_kiem = 0`; B5 khi `lo <= hi` thì `mid = (lo + hi) // 2`, đếm một lần kiểm tra, nếu `trips_needed(weights, mid) <= max_trips` thì ghi `tai_trong = mid` và thu đoạn về bên trái (`hi = mid - 1`), ngược lại thu đoạn về bên phải (`lo = mid + 1`); B6 trả `(tai_trong, so_lan_kiem)`.

**Câu bất biến của vòng lặp**: sau mỗi vòng, mọi tải trọng `< lo` đều *không* chở hết trong `max_trips` chuyến, mọi tải trọng `> hi` đều *có* chở hết và `tai_trong` là tải trọng nhỏ nhất trong số đã kiểm tra và đúng. Vì đoạn co lại một nửa mỗi vòng, khi `lo > hi` thì `tai_trong` chính là tải trọng đúng nhỏ nhất.

**`plan`** — như `trips_needed` nhưng tích lũy các kiện vào list `chuyen`; khi vượt tải trọng thì đẩy `chuyen` vào `cac_chuyen` và khởi động chuyến mới; chuyến cuối đẩy ra sau vòng lặp. Dùng `dang_chuyen` chạy song song để không phải tính lại `sum(chuyen)` mỗi kiện.

```mermaid
flowchart TD
    A[min_capacity weights max_trips] --> B{"weights rỗng?"}
    B -- có --> E1["trả 'Không có kiện'"]
    B -- không --> C{"max_trips <= 0?"}
    C -- có --> E2["trả 'Số chuyến không hợp lệ: max_trips'"]
    C -- không --> D{"có kiện <= 0?"}
    D -- có --> E3["trả 'Khối lượng không hợp lệ: kho_luong'"]
    D -- không --> F["lo = max, hi = sum, tai_trong = hi"]
    F --> G{"lo <= hi?"}
    G -- không --> J["trả (tai_trong, so_lan_kiem)"]
    G -- có --> H["mid = (lo + hi) // 2, so_lan_kiem += 1"]
    H --> I{"trips_needed(weights, mid) <= max_trips?"}
    I -- đúng --> K["tai_trong = mid, hi = mid - 1"]
    I -- sai --> L["lo = mid + 1"]
    K --> G
    L --> G
```

## 4. Chạy tay max_trips = 3

`W = [12, 7, 30, 8, 15, 22, 5, 9]`, `lo = 30`, `hi = 108` (số chuyến lấy từ `trips_needed` chạy thật):

| Vòng | lo | hi | mid | Số chuyến | Quyết định |
|---|---|---|---|---|---|
| 1 | 30 | 108 | 69 | 2 | đúng (2 ≤ 3) → ghi 69, `hi = 68` |
| 2 | 30 | 68 | 49 | 3 | đúng (3 ≤ 3) → ghi 49, `hi = 48` |
| 3 | 30 | 48 | 39 | 4 | sai (4 > 3) → `lo = 40` |
| 4 | 40 | 48 | 44 | 4 | sai → `lo = 45` |
| 5 | 45 | 48 | 46 | 4 | sai → `lo = 47` |
| 6 | 47 | 48 | 47 | 4 | sai → `lo = 48` |
| 7 | 48 | 48 | 48 | 4 | sai → `lo = 49` |

`lo = 49 > hi = 48` → dừng, trả `(49, 7)`: khớp chữ ký số của kịch bản chạy thử và của `test_kich_ban_cua_de`. Vòng 2 ghi 49 rồi vẫn thu đoạn sang trái thay vì dừng ngay, vì các vòng 3–7 chứng minh mọi tải trọng 30…48 đều cần 4 chuyến — đó chính là bẫy 2.

## 5. Bộ dữ liệu thử

Cột "mong đợi" tính tay trước (số chuyến suy từ cách xếp lần lượt), cột "chạy thật" là output trên máy đo.

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `trips_needed(W, 40)` | 4 — xếp tay: 12+7=19, +30=49>40 dừng chuyến 1; 30+8=38, +15=53>40 dừng chuyến 2; 15+22=37, +5=42>40 dừng chuyến 3; còn 5+9 → 4 chuyến | 4, `plan(W, 40)` = `[[12, 7], [30, 8], [15, 22], [5, 9]]` |
| `min_capacity(W, 3)` | 49, kiểm tra 7 lần theo mục 4 | `(49, 7)` |
| `min_capacity(W, 1)` | 108 = tổng khối lượng, một chuyến duy nhất | `(108, 7)` |
| `min_capacity(W, 8)` | 30 = kiện nặng nhất (8 chuyến = 8 kiện, bẫy 3) | `(30, 6)` |
| `min_capacity(W, 10)` | 30 (nhiều chuyến hơn số kiện vẫn không nhỏ hơn kiện nặng nhất) | `(30, 6)` |
| `min_capacity(W, 4)` | 36 — tại 36 xếp vừa `[22, 5, 9]` tổng 36 nên chỉ 4 chuyến; tại 35 ba kiện đó phải tách thành `[22, 5]` và `[9]` nên thành 5 chuyến, vậy 36 là nhỏ nhất | `(36, 6)` |
| `min_capacity(W, 0)` | `"Số chuyến không hợp lệ: 0"` (bẫy 4) | `"Số chuyến không hợp lệ: 0"` |
| `min_capacity([], 3)` | `"Không có kiện"` (bẫy 4) | `"Không có kiện"` |
| `min_capacity([5, 0, 7], 2)` | `"Khối lượng không hợp lệ: 0"` (bẫy 4) | `"Khối lượng không hợp lệ: 0"` |
| `min_capacity([5, -2], 2)` | `"Khối lượng không hợp lệ: -2"` (bẫy 4, số âm) | `"Khối lượng không hợp lệ: -2"` |
| `plan(W, 49)` | `[[12, 7, 30], [8, 15, 22], [5, 9]]` — tổng 49, 45, 14 đều ≤ 49 | khớp, 3 chuyến |
| `len(plan(W, 48))` | 4 — chứng tỏ 48 không đủ, tức 49 là đúng nhỏ nhất (bẫy 2) | 4: `[[12, 7], [30, 8], [15, 22, 5], [9]]` |
| `min_capacity([30, 30, 30], 3)` | 30 — mỗi kiện một chuyến, không nhỏ hơn được nữa | `(30, 5)` |
| `min_capacity([5, 5], 9)` | 5 (bẫy 3 với list ngắn) | `(5, 2)` |
| 200 bộ ngẫu nhiên, đối chiếu vét cạn | khớp hoàn toàn | 0 bộ lệch |

Năm bẫy đều phủ: bẫy 1 (`min_capacity` không bao giờ gọi `trips_needed` dưới 30 nhờ `lo = max`), bẫy 2 (`len(plan(W, 48))` = 4), bẫy 3 (3 dòng `max_trips` lớn), bẫy 4 (4 dòng dữ liệu sai), bẫy 5 (mục 6). `pytest -q` xanh 5/5; `python tai_trong_xe.py` in đúng 6 dòng kịch bản.

## 6. Độ phức tạp

Gọi `n` là số kiện, `S = sum(weights)`. Một lần `trips_needed` là O(n); tìm nhị phân trên đoạn `[max(weights), S]` gọi nó O(log S) lần, nên `min_capacity` là **O(n log S)**; `plan` là O(n). Với 100.000 kiện đo được: một lần `trips_needed` tốn **6,33 ms** (min 50 lượt), `min_capacity` chỉ gọi **25 lần** → **0,158 s** (cả phép đo là 0,166 s), tải trọng ra 100.336 kg và `250 < trips_needed(c-1) = 251` chứng minh tính nhỏ nhất.

Thử lần lượt từng tải trọng (cách bản thử nghiệm đầu tiên của nhóm làm) gọi `trips_needed` `c - max(weights) + 1` lần — với cùng bộ dữ liệu lớn là **99.837 lần ≈ 632 s ≈ 10,5 phút**, gấp khoảng 4.000 lần số phép kiểm của nhị phân. Chạy thật trên cỡ nhỏ hơn để có con số trực tiếp:

| Cỡ dữ liệu | Vet cạn từng tải trọng | Tìm nhị phân | Chênh lệch |
|---|---|---|---|
| 5.000 kiện, 50 chuyến (chạy thật) | 25.097 lần gọi = 7,94 s | 20 lần gọi = 0,007 s | 1.200 lần |
| 100.000 kiện, 250 chuyến (ngoại suy từ 6,33 ms/lần) | 99.837 lần ≈ 632 s | 25 lần = 0,158 s | ≈ 4.000 lần |

Số lần kiểm tra của nhị phân bị chặn bởi `log2(S - max) + 1`, tức không vượt `bit_length(S) + 1` theo yêu cầu bẫy 5: với `S = 25.040.986` có `bit_length = 25` nên ngưỡng là 26, số đo được là 25 — đạt. Ở dữ liệu nhỏ, `min_capacity(W, d)` cho `d = 1…11` cần 6–7 lần gọi, trong khi vét cạn cần 20 lần cho `d = 3` (49 - 30 + 1). Sự khác biệt giữa O(n log S) và O(n·S) không nằm ở hệ số mà ở chỗ log S gần như không đổi khi tổng khối lượng tăng: tăng `S` lên 1.000 lần chỉ thêm khoảng 10 phép kiểm, còn vét cạn tăng 1.000 lần.
