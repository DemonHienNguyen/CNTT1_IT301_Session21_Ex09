"""Gợi ý combo hai dịch vụ dùng hết voucher trên iVIVU: vét cạn để đối chiếu, bảng băm để chạy thật."""


def clean_prices(services):
    """Có sẵn. Trả list giá theo đúng thứ tự của services (mỗi phần tử là bộ (tên, giá))."""
    return [price for name, price in services]


def find_combo_brute(prices, voucher):
    """Vét cạn: trả (i, j) đầu tiên với i < j, hai giá đều lớn hơn 0 và tổng bằng voucher; không có thì None."""
    # raise NotImplementedError
    for i in range(len(prices)):
        if prices[i] <= 0:
            continue
        for j in range(i + 1, len(prices)):
            if prices[j] <= 0:
                continue
            if (prices[i] + prices[j] == voucher):
                return i, j
    return None


def find_combo_hash(prices, voucher):
    """Duyệt một lượt với từ điển: trả (i, j) với i < j, hai giá đều lớn hơn 0 và tổng bằng voucher; không có thì None."""
    # raise NotImplementedError
    seen = {}
    for idx, price in enumerate(prices):
        if price <= 0:
            continue
        need = voucher - price
        if need in seen:
            return seen[need], idx 
        else:
            seen[price] = idx
    return None


def suggest(services, voucher):
    """Dòng gợi ý cho một voucher: "Voucher 730: Spa + Tour nửa ngày (480 + 250)" hoặc "Voucher 960: chưa có combo phù hợp"."""
    # raise NotImplementedError
    prices = clean_prices(services)
    result = find_combo_hash(prices, voucher)
    if result is None:
        return f"Voucher {voucher}: chưa có combo phù hợp"
    return f"Voucher {voucher}: {services[result[0]][0]} + {services[result[1]][0]} ({services[result[0]][1]} + {services[result[1]][1]})"

def suggest_all(services, vouchers):
    """List dòng gợi ý cho từng voucher, thêm một dòng tổng "Có combo: <a>/<b> voucher"."""
    # raise NotImplementedError
    line = []
    total_combo = 0
    for voucher in vouchers:
        line.append(suggest(services, voucher))
    for item in line:
        if "chưa có combo phù hợp" not in item:
            total_combo += 1
    line.append(f"Có combo: {total_combo}/{len(line)} voucher")
    return line


if __name__ == "__main__":
    services = [("Đưa đón sân bay", 150), ("Bữa tối", 320), ("Spa", 480), ("Thuê xe máy", 0),
                ("Tour nửa ngày", 250), ("Bữa tối trên du thuyền", 600), ("Massage chân", 410), ("Tour đêm", 250)]
    for line in suggest_all(services, [730, 500, 960, 150, 1080]):
        print(line)
    print(suggest_all([], [500]))
