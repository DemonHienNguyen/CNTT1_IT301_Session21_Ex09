# Phân tích và thiết kế: gợi ý combo dùng hết voucher

## 1. Input / Output

### 1.1. `find_combo_brute(prices, voucher)`

- **Input**
  - `prices`: list các giá dịch vụ, mỗi phần tử là số nguyên hoặc số thực.
  - `voucher`: giá trị voucher cần dùng hết.
- **Output hợp lệ**
  - Trả `(i, j)` với `i < j`, `prices[i] > 0`, `prices[j] > 0` và
    `prices[i] + prices[j] == voucher`.
  - Nếu có nhiều cặp, trả cặp đầu tiên theo thứ tự hai vòng lặp:
    `i` tăng dần, với mỗi `i` thì `j` tăng dần.
- **Output bẫy**
  - Không có cặp hợp lệ: `None`.
  - List rỗng hoặc chỉ một phần tử: `None`.
  - Giá 0 hoặc âm: không tham gia, nên `None` nếu chỉ có các giá này.
  - Hai dịch vụ cùng giá: có thể tạo cặp hợp lệ, ví dụ `[250, 250]`, voucher 500
    trả `(0, 1)`.
  - Ghép chính nó: chỉ có một dịch vụ 480, voucher 960 -> `None`.

### 1.2. `find_combo_hash(prices, voucher)`

- **Input**
  - `prices`: list các giá dịch vụ.
  - `voucher`: giá trị voucher.
- **Output hợp lệ**
  - Trả một cặp `(i, j)` hợp lệ với `i < j`, hai giá đều lớn hơn 0 và tổng bằng
    voucher.
  - Không cần trả cặp đầu tiên của vét cạn. Khi có nhiều cặp, hash có thể trả
    cặp khác nhưng vẫn hợp lệ.
  - Khi nhiều phần tử cùng giá, từ điển phải giữ vị trí đầu tiên của giá đó.
- **Output bẫy**
  - Không có cặp: `None`.
  - List rỗng hoặc một phần tử: `None`.
  - Giá 0 hoặc âm: bỏ qua, không ghi vào từ điển.
  - Hai dịch vụ cùng giá: `[250, 250]`, voucher 500 -> `(0, 1)`.
  - Ghép chính nó: `[480]`, voucher 960 -> `None`.

### 1.3. `suggest(services, voucher)`

- **Input**
  - `services`: list các bộ `(tên_dịch_vụ, giá)`, theo thứ tự hiển thị.
  - `voucher`: giá trị voucher.
- **Output hợp lệ**
  - Có combo:
    `"Voucher <voucher>: <tên_1> + <tên_2> (<giá_1> + <giá_2>)"`
  - Tên và giá lấy theo đúng index mà `find_combo_hash` trả.
  - Ví dụ:
    `"Voucher 730: Spa + Tour nửa ngày (480 + 250)"`
- **Output bẫy**
  - Không có combo:
    `"Voucher <voucher>: chưa có combo phù hợp"`
  - `services` rỗng -> dòng chưa có combo.
  - Dịch vụ index 0 có giá dương -> vẫn có thể tạo combo; index 0 không được
    hiểu là giá 0.

### 1.4. `suggest_all(services, vouchers)`

- **Input**
  - `services`: list các bộ `(tên_dịch_vụ, giá)`.
  - `vouchers`: list các giá trị voucher theo thứ tự cần gợi ý.
- **Output**
  - List các dòng gợi ý theo đúng thứ tự `vouchers`.
  - Thêm dòng cuối:
    `"Có combo: <a>/<b> voucher"`
  - `a` là số voucher có combo, `b` là tổng số voucher.
- **Bẫy**
  - `services` rỗng: mọi voucher đều dòng chưa có combo; dòng tổng có `0/b`.
  - `vouchers` rỗng: chỉ trả `["Có combo: 0/0 voucher"]`.
  - Một voucher có combo: dòng tổng tăng `a`.

## 2. Quy trình bốn bước Lesson 01

### Bước 1: Lời giải vét cạn

Với `prices`, dùng hai vòng lặp:

```text
for i từ 0 đến n - 1:
    for j từ i + 1 đến n - 1:
        nếu prices[i] > 0, prices[j] > 0
        và prices[i] + prices[j] == voucher:
            trả (i, j)
```

Hai vòng lặp đảm bảo `i < j`, nên không ghép một dịch vụ với chính nó.
Giá 0 hoặc âm bị bỏ qua.

### Bước 2: Phần việc lặp thừa của vét cạn

Với mỗi `j`, vét cạn phải thử lại nhiều `i` khác nhau để tìm:

```text
prices[i] == voucher - prices[j]
```

Nếu có `n` phần tử, vòng ngoài thử `i`, vòng trong thử `j`, nên số cặp được xét
gần bằng:

```text
n(n - 1) / 2
```

Ví dụ n = 100.000:

```text
100000 * 99999 / 2 = 4.99995 tỷ cặp
```

Với mỗi `j`, phần việc “giá nào đã xuất hiện trước đó và có thể ghép với
`prices[j]`?” được lặp lại nhiều lần. Đây chính là phần việc thừa.

### Bước 3: Kỹ thuật được chọn và vì sao không chọn hai con trỏ

Chọn **bảng băm / từ điển**.

- Với mỗi giá `price`, tính `need = voucher - price`.
- Tra `need` trong từ điển trước.
- Nếu có `need`, cặp `(seen[need], idx)` hợp lệ.
- Nếu chưa có, ghi `price -> index` sau.
- Duyệt một lần từ trái sang phải, không xếp lại list.
- Từ điển giữ vị trí đầu tiên của một giá bằng cách chỉ ghi khi giá chưa có.

Không chọn hai con trỏ vì hai con trỏ thường yêu cầu danh sách đã được sắp xếp.
Ở bài này:

- danh sách dịch vụ phải giữ đúng thứ tự hiển thị;
- không được xếp lại;
- kết quả của hash phải dùng đúng index trong list gốc.

Nếu sắp xếp list để dùng hai con trỏ, phải lưu thêm index gốc hoặc tạo list
chứa `(giá, index)`, nhưng đó là một bước xử lý thêm và có thể làm mất tính
đơn giản. Bảng băm duyệt một lượt vừa giữ thứ tự, vừa tìm nhanh.

### Bước 4: Cách đối chiếu

1. Chạy `find_combo_brute` làm bản đối chiếu.
2. Chạy `find_combo_hash` trên cùng `prices` và `voucher`.
3. Nếu brute trả `None`, hash cũng phải trả `None`.
4. Nếu brute có cặp, hash có thể trả cặp khác, nhưng:
   - `i < j`
   - `0 <= i < j < len(prices)`
   - `prices[i] > 0`
   - `prices[j] > 0`
   - `prices[i] + prices[j] == voucher`
5. Với random 400 bộ dữ liệu nhỏ, kiểm tra hai hàm cùng kết luận.

## 3. Giải thuật `find_combo_hash` từng bước

### B1: Khởi tạo

```python
seen = {}
```

`seen` là từ điển:

```text
giá -> index đầu tiên của giá đó
```

### B2: Duyệt từng giá

```python
for idx, price in enumerate(prices):
```

`idx` là index trong list gốc, `price` là giá hiện tại.

### B3: Bỏ giá không hợp lệ

```python
if price <= 0:
    continue
```

Giá 0 hoặc âm không được tham gia combo.

### B4: Tính giá còn thiếu

```python
need = voucher - price
```

Nếu đã có giá `need` trước đó, thì:

```text
need + price == voucher
```

### B5: Tra trước, ghi sau

```python
if need in seen:
    return seen[need], idx
```

`seen[need]` là index của giá còn thiếu, `idx` là index của giá hiện tại.
Vì duyệt từ trái sang phải nên `seen[need] < idx`.

Sau đó mới ghi giá hiện tại:

```python
if price not in seen:
    seen[price] = idx
```

Đây là **tra trước, ghi sau**.

Nếu ghi trước khi tra, một phần tử có thể ghép với chính nó. Ví dụ list `[480]`,
voucher 960:

```text
need = 960 - 480 = 480
```

Nếu ghi trước, `seen[480]` đã có chính phần tử này và hash trả `(0, 0)`,
nhưng yêu cầu là `i < j`.

### B6: Không có cặp

Sau khi duyệt hết:

```python
return None
```

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Khởi tạo seen = {}]
    B --> C{Còn phần tử price tại idx?}
    C -- Không --> Z([Trả None])
    C -- Có --> D{price > 0?}
    D -- Không --> C
    D -- Có --> E[need = voucher - price]
    E --> F{need có trong seen?}
    F -- Có --> G[Trả seen[need], idx]
    F -- Không --> H{price đã có trong seen?}
    H -- Có --> C
    H -- Không --> I[seen[price] = idx]
    I --> C
    G --> K([Kết thúc])
    Z --> K
```

## 4. Chạy tay voucher 730 và 500

Danh sách giá:

```text
index : 0    1    2    3    4    5    6    7
giá   : 150  320  480  0    250  600  410  250
```

Giá 0 bị bỏ qua.
Từ điển giữ vị trí đầu tiên của một giá.

### 4.1. Voucher 730

| j | Giá hiện tại | need | seen trước khi tra | Kết quả |
|---|---|---|---|---|
| 0 | 150 | 580 | `{}` | Chưa có; ghi `150 -> 0` |
| 1 | 320 | 410 | `{150: 0}` | Chưa có; ghi `320 -> 1` |
| 2 | 480 | 250 | `{150: 0, 320: 1}` | Chưa có; ghi `480 -> 2` |
| 3 | 0 | - | `{150: 0, 320: 1, 480: 2}` | Bỏ qua giá 0 |
| 4 | 250 | 480 | `{150: 0, 320: 1, 480: 2}` | Tìm thấy `480 -> 2`; trả `(2, 4)` |

Output:

```text
Voucher 730: Spa + Tour nửa ngày (480 + 250)
```

### 4.2. Voucher 500

| j | Giá hiện tại | need | seen trước khi tra | Kết quả |
|---|---|---|---|---|
| 0 | 150 | 350 | `{}` | Chưa có; ghi `150 -> 0` |
| 1 | 320 | 180 | `{150: 0}` | Chưa có; ghi `320 -> 1` |
| 2 | 480 | 20 | `{150: 0, 320: 1}` | Chưa có; ghi `480 -> 2` |
| 3 | 0 | - | `{150: 0, 320: 1, 480: 2}` | Bỏ qua giá 0 |
| 4 | 250 | 250 | `{150: 0, 320: 1, 480: 2}` | Chưa có; ghi `250 -> 4` |
| 5 | 600 | -100 | `{150: 0, 320: 1, 480: 2, 250: 4}` | Chưa có; ghi `600 -> 5` |
| 6 | 410 | 90 | `{150: 0, 320: 1, 480: 2, 250: 4, 600: 5}` | Chưa có; ghi `410 -> 6` |
| 7 | 250 | 250 | `{150: 0, 320: 1, 480: 2, 250: 4, 600: 5, 410: 6}` | Tìm thấy `250 -> 4`; trả `(4, 7)` |

Output:

```text
Voucher 500: Tour nửa ngày + Tour đêm (250 + 250)
```

## 5. Bộ dữ liệu thử

Các dòng dưới đây phủ:

1. Ghép chính nó.
2. Dịch vụ chưa có giá.
3. List rỗng hoặc một phần tử.
4. Hai hàm cùng kết luận.
5. Dữ liệu lớn.
6. Nhiều dịch vụ cùng giá và giữ vị trí đầu tiên.

### 5.1. Kết quả mong đợi tính tay

| STT | Input | Mong đợi brute | Mong đợi hash |
|---|---|---|---|
| 1 | `prices=[480]`, `voucher=960` | `None` | `None` |
| 2 | `prices=[150,320,480,0,250,600,410,250]`, `voucher=150` | `None` | `None` |
| 3 | `prices=[0,0]`, `voucher=0` | `None` | `None` |
| 4 | `prices=[-50,300,250]`, `voucher=250` | `None` | `None` |
| 5 | `prices=[]`, `voucher=500` | `None` | `None` |
| 6 | `prices=[250,250]`, `voucher=500` | `(0,1)` | `(0,1)` |
| 7 | `prices=[250,100,250,250]`, `voucher=500` | `(0,2)` | `(0,2)` |
| 8 | `prices=[250,100,250,350]`, `voucher=600` | `(0,3)` | `(0,3)` |
| 9 | `prices=[150,350]`, `voucher=500` | `(0,1)` | `(0,1)` |
| 10 | `prices=[0,250]`, `voucher=250` | `None` | `None` |

### 5.2. Kết quả chạy thật hiện tại trước khi sửa

Lưu ý: đây là kết quả của code hiện tại, chưa sửa các lỗi đã phân tích.
Sau khi sửa code, cần chạy lại và cập nhật cột này.

| STT | Kết quả brute hiện tại | Kết quả hash hiện tại |
|---|---|---|
| 1 | `None` | `None` |
| 2 | `(0,3)` | `(0,3)` |
| 3 | `(0,1)` | `(0,1)` |
| 4 | `None` | `(0,1)` |
| 5 | `None` | `None` |
| 6 | `(0,1)` | `(0,1)` |
| 7 | `(0,2)` | `(0,2)` |
| 8 | `(0,3)` | `(2,3)` |
| 9 | `(0,1)` | `(0,1)` |
| 10 | `(0,1)` | `(0,1)` |

Các sai khác nhau:

- STT 2: brute và hash ghép 150 với giá 0.
- STT 3: brute và hash chấp nhận hai giá 0.
- STT 4: brute bỏ giá âm nên `None`, hash ghép `-50 + 300`.
- STT 8: hash ghi đè vị trí 250 đầu tiên nên trả `(2,3)` thay vì giữ `(0,3)`.
- STT 10: brute và hash ghép giá 0 với 250.

### 5.3. Kết quả sau khi sửa

Sau khi sửa:

```python
if prices[i] <= 0:
    continue
```

```python
if prices[j] <= 0:
    continue
```

```python
if price <= 0:
    continue
```

```python
if price not in seen:
    seen[price] = idx
```

cần chạy lại:

```powershell
python -m pytest -q
```

Sau đó cập nhật cột “Kết quả chạy thật hiện tại” thành kết quả chạy thật sau
sửa. Kết quả mong đợi trong bảng 5.1 là kết quả phải đạt.

### 5.4. Dữ liệu lớn

Test 100.000 dịch vụ:

```python
services = [("DV%d" % k, k + 1) for k in range(100000)]
vouchers = [10 ** 9] * 29 + [199999]
```

Kết quả mong đợi:

```text
Voucher 199999: DV99998 + DV99999 (99999 + 100000)
Có combo: 1/30 voucher
```

29 voucher bằng `10^9` không có combo.
Voucher cuối 199999 có cặp:

```text
99999 + 100000 = 199999
```

## 6. Độ phức tạp

### 6.1. `find_combo_brute`

Giả sử có `n` giá:

- Thời gian:
  - Tốt nhất: `O(1)` nếu cặp đầu tiên ngay tại `(0,1)`.
  - Xấu nhất: `O(n²)` nếu không có cặp hoặc cặp ở cuối.
- Bộ nhớ phụ:
  - `O(1)`.
- Số cặp được xét xấu nhất:

```text
n(n - 1) / 2
```

Với n = 100.000:

```text
100000 * 99999 / 2 = 4.99995 tỷ cặp
```

Đây là lý do không dùng vét cạn làm bản chạy thật với dữ liệu lớn.

### 6.2. `find_combo_hash`

Giả sử từ điển có tra/ghi trung bình `O(1)`:

- Thời gian:
  - `O(n)` cho một voucher.
  - Với 30 voucher, nếu mỗi voucher duyệt lại list một lần:
    `O(30n)`, vẫn tuyến tính theo tổng số voucher.
- Bộ nhớ phụ:
  - `O(n)` cho từ điển `seen`.
- Duyệt:
  - Chỉ một vòng `for`.
  - Không xếp lại list.
  - Không dùng `collections`.

### 6.3. `suggest_all`

Nếu có `m` voucher:

- Mỗi voucher gọi `find_combo_hash`.
- Mỗi lần hash duyệt list `n` phần tử.
- Thời gian:
  - `O(mn)` trong trường hợp xấu.
- Bộ nhớ phụ:
  - `O(n)` cho từ điển của một lần hash.
  - `O(m)` cho list dòng gợi ý.

Với 100.000 dịch vụ và 30 voucher:

```text
30 * 100000 = 3.000.000
```

phần tử được duyệt ở mức lý thuyết, nên đáp ứng giới hạn 2 giây trong môi
trường test.
