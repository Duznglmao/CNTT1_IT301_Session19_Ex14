"""Chọn tải trọng xe nhỏ nhất để chở hết kiện theo thứ tự tuyến trong số chuyến cho phép (GHN)."""


def trips_needed(weights, capacity):
    """Số chuyến khi xếp kiện lần lượt, đầy thì sang chuyến mới; mọi kiện phải không nặng hơn capacity."""
    so_chuyen = 1
    dang_chuyen = 0
    for kho_luong in weights:
        if dang_chuyen + kho_luong > capacity:
            so_chuyen += 1
            dang_chuyen = kho_luong
        else:
            dang_chuyen += kho_luong
    return so_chuyen


def min_capacity(weights, max_trips):
    """(tải trọng nhỏ nhất chở hết trong tối đa max_trips chuyến, số lần gọi trips_needed); dữ liệu sai trả thông báo."""
    if not weights:
        return "Không có kiện"
    if max_trips <= 0:
        return "Số chuyến không hợp lệ: " + str(max_trips)
    for kho_luong in weights:
        if kho_luong <= 0:
            return "Khối lượng không hợp lệ: " + str(kho_luong)
    lo, hi = max(weights), sum(weights)
    tai_trong = hi
    so_lan_kiem = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        so_lan_kiem += 1
        if trips_needed(weights, mid) <= max_trips:
            tai_trong = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return tai_trong, so_lan_kiem


def plan(weights, capacity):
    """List các chuyến (mỗi chuyến là list khối lượng) khi xếp lần lượt với tải trọng capacity."""
    cac_chuyen = []
    chuyen = []
    dang_chuyen = 0
    for kho_luong in weights:
        if dang_chuyen + kho_luong > capacity:
            cac_chuyen.append(chuyen)
            chuyen = []
            dang_chuyen = 0
        chuyen.append(kho_luong)
        dang_chuyen += kho_luong
    if chuyen:
        cac_chuyen.append(chuyen)
    return cac_chuyen


if __name__ == "__main__":
    weights = [12, 7, 30, 8, 15, 22, 5, 9]
    for max_trips in [3, 1, 8, 10]:
        print(max_trips, "chuyến ->", min_capacity(weights, max_trips))
    capacity, _ = min_capacity(weights, 3)
    print("Kế hoạch:", plan(weights, capacity))
    print(min_capacity([], 3), "|", min_capacity(weights, 0), "|", min_capacity([5, 0, 7], 2))
