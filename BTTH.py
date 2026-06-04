def find_blood_bag_index(inventory, bag_id):
    id_clean = bag_id.strip().upper()
    for index, bag in enumerate(inventory):
        if bag.split("-")[0] == id_clean:
            return index
    return -1

def display_inventory(inventory):
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print("--- DANH SÁCH KHO MÁU ---")
    print(f"{'Mã Túi':<7} | {'Người Hiến':<16} | {'Nhóm Máu':<8} | {'Thể Tích':<8} | Ngày Hết Hạn")
    print("-" * 62)
    
    total_volume = 0
    for bag in inventory:
        parts = bag.split("-")
        bag_id = parts[0]
        donor_name = parts[1]
        blood_type = parts[2]
        volume = int(parts[3])
        expiry_date = parts[4]
        
        total_volume += volume
        print(f"{bag_id:<7} | {donor_name:<16} | {blood_type:<8} | {volume} ml   | {expiry_date}")
        
    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")

def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")
    
    bag_id = input("Nhập mã túi máu mới: ").strip().upper()
    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return
        
    if find_blood_bag_index(inventory, bag_id) != -1:
        print(f"\nLỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
        return

    donor_input = input("Nhập tên người hiến: ").strip()
    if donor_input == "":
        print("\nLỗi: Tên người hiến không được để trống!")
        return
    donor_name = donor_input.title()

    blood_type = input("Nhập nhóm máu: ").strip().upper()

    volume_input = input("Nhập thể tích (ml): ").strip()
    if not volume_input.isdigit() or int(volume_input) <= 0:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return
    volume = int(volume_input)

    expiry_date = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    new_bag = f"{bag_id}-{donor_name}-{blood_type}-{volume}-{expiry_date}"
    inventory.append(new_bag)
    
    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")
    print("\nSau khi chuẩn hóa, dữ liệu được lưu vào list là:")
    print(new_bag)

def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    bag_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    
    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, bag_id)
    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return

    new_expiry = input("Nhập ngày hết hạn mới: ").strip()
    
    parts = inventory[index].split("-")
    parts[4] = new_expiry
    updated_bag = "-".join(parts)
    
    inventory[index] = updated_bag
    print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!")

def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")
    bag_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()

    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, bag_id)
    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return

    inventory.pop(index)
    print(f"\nThành công: Đã xuất túi máu {bag_id} khỏi kho!")

def main():
    blood_inventory = [
        "BL001-Nguyen Van A-O+-250-31/12/2026",
        "BL002-Tran Thi B-A--350-15/11/2026",
        "BL003-Le Van C-AB+-250-20/10/2026"
    ]

    while True:
        print("""
===== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình 
======================================== """)
        
        choose = input("Chọn chức năng (1-5): ").strip()

        match choose:
            case "1":
                display_inventory(blood_inventory)
            case "2":
                add_blood_bag(blood_inventory)
            case "3":
                update_expiry(blood_inventory)
            case "4":
                remove_blood_bag(blood_inventory)
            case "5":
                print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case _:
                print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

main()