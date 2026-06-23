from tabulate import tabulate


class Vehicle:
    def __init__(self, id, vehicle_name, license_plate, base_maintenance_fee, kilometers, cost_per_km):
        self.id = id
        self.vehicle_name = vehicle_name
        self.license_plate = license_plate
        self.base_maintenance_fee = base_maintenance_fee
        self.kilometers = kilometers
        self.cost_per_km = cost_per_km
        self.total_maintenance_cost = 0
        self.maintenance_type = ""

    def calculate_maintenance_cost(self):
        self.total_maintenance_cost = self.base_maintenance_fee + \
            self.kilometers * self.cost_per_km

    def classify_maintenance(self):
        if self.total_maintenance_cost < 1000000:
            self.maintenance_type = "Thấp"
        elif self.total_maintenance_cost < 5000000:
            self.maintenance_type = "Trung bình"
        elif self.total_maintenance_cost < 15000000:
            self.maintenance_type = "Cao"
        else:
            self.maintenance_type = "Rất cao"


class VehicleManager:
    def __init__(self):
        self.vehicles = []

    def check_space(self, message):
        while True:
            info = input(message).strip()

            if info == "":
                print("Không được để rỗng")
                continue
            return info

    def input_number(self, message):
        while True:
            try:
                number = int(input(message).strip())

                if number < 0:
                    print("Vui lòng nhập giá trị phải lớn hơn hoặc bằng 0")
                    continue
                return number

            except ValueError:
                print("Vui lòng nhập số")

    def find_id(self, vehicle_id):
        for vehicle in self.vehicles:
            if vehicle.id == vehicle_id:
                return vehicle
        return None

    def add_vehicle(self):
        while True:
            new_id = self.check_space("Nhập mã phương tiện thêm mới: ").upper()

            if self.find_id(new_id):
                print("Mã phương tiện đã tồn tại")
                continue
            break

        name = self.check_space("Nhập tên phương tiện: ").title()
        license_plate = self.check_space("Nhập biển số xe: ").upper()
        base_maintenance_fee = self.input_number("Nhập phí bảo trì cố định: ")
        kilometers = self.input_number("Nhập số km đã đi: ")
        cost_per_km = self.input_number("Nhập chi phí bảo trì mỗi km: ")

        new_vehicle = Vehicle(new_id, name, license_plate,
                              base_maintenance_fee, kilometers, cost_per_km)
        new_vehicle.calculate_maintenance_cost()
        new_vehicle.classify_maintenance()

        self.vehicles.append(new_vehicle)
        print("Thêm phương tiện thành công!")

    def show_all(self):
        if not self.vehicles:
            print("Danh sách phương tiện đang rỗng!")
            return

        table = []
        print("--- DANH SÁCH PHƯƠNG TIỆN HIỆN CÓ ---")
        for vehicle in self.vehicles:
            table.append([vehicle.id, vehicle.vehicle_name, vehicle.license_plate, f"{vehicle.base_maintenance_fee:,.0f}", f"{vehicle.kilometers} km", 
                          f"{vehicle.cost_per_km:,.0f}", f"{vehicle.total_maintenance_cost:,.0f} VND", vehicle.maintenance_type])

        display = tabulate(table,
                           headers=["Mã phương tiện", "Tên phương tiện", "Biển số xe", "Phí bảo trì cố định",
                                    "Số km đã đi", "Chi phí/km", "Tổng chi phí bảo trì", "Phân loại chi phí"],
                           tablefmt="grid")
        print(display)


    def update_vehicle(self):
        if not self.vehicles:
            print("Danh sách phương tiện đang rỗng!")
            return
        
        update_id = self.check_space("Nhập mã phương tiện cần cập nhật: ").upper()
        found = self.find_id(update_id)
        if not found:
            print("Không tìm thấy phương tiện cần cập nhật!")
            return
        new_fee = self.input_number("Nhập phí bảo trì cố định mới: ")
        new_kilometers = self.input_number("Nhập số km đã đi mới: ")
        new_cost = self.input_number("Nhập chi phí bảo trì mỗi km mới: ")

        found.base_maintenance_fee = new_fee
        found.kilometers = new_kilometers
        found.cost_per_km = new_cost
        found.calculate_maintenance_cost()
        found.classify_maintenance()
        print("Cập nhật phương tiện thành công!")


    def delete_vehicle(self):
        if not self.vehicles:
            print("Danh sách phương tiện đang rỗng!")
            return
        
        delete_id = self.check_space("Nhập mã phương tiện cần xóa: ").upper()
        found = self.find_id(delete_id)
        if not found:
            print("Không tìm thấy phương tiện cần xóa!")
            return
        while True:
            is_confirmed = input("Bạn có chắc muốn xóa phương tiện này không? (Y/N): ").strip().upper()

            if is_confirmed == "Y":
                self.vehicles.remove(found)
                print("Xóa phương tiện thành công!")
                break
            elif is_confirmed == "N":
                print("Đã hủy thao tác xóa!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập đúng Y hoặc N")


    def search_vehicle(self):
        if not self.vehicles:
            print("Danh sách phương tiện đang rỗng!")
            return
        
        keyword = self.check_space("Nhập tên phương tiện hoặc biển số xe: ")
        result = []
        print("--- DANH SÁCH PHƯƠNG TIỆN ĐƯỢC TÌM THẤY ---")
        valid = False
        for vehicle in self.vehicles:
            if keyword.lower() in vehicle.vehicle_name.lower() or keyword.upper() in vehicle.license_plate:
                result.append(vehicle)
                valid = True
        if not valid:
            print("Không tìm thấy phương tiện phù hợp!")
            return

        table = []
        for vehicle in result:
            table.append([vehicle.id, vehicle.vehicle_name, vehicle.license_plate, f"{vehicle.base_maintenance_fee:,.0f}", f"{vehicle.kilometers} km", 
                            f"{vehicle.cost_per_km:,.0f}", f"{vehicle.total_maintenance_cost:,.0f} VND", vehicle.maintenance_type])
        display = tabulate(table,
                        headers=["Mã phương tiện", "Tên phương tiện", "Biển số xe", "Phí bảo trì cố định",
                                    "Số km đã đi", "Chi phí/km", "Tổng chi phí bảo trì", "Phân loại chi phí"],
                        tablefmt="grid")
        print(display)


def main():
    manager = VehicleManager()
    while True:
        choice = input('''
================ MENU ================
1. Hiển thị danh sách phương tiện
2. Thêm phương tiện mới
3. Cập nhật phương tiện
4. Xóa phương tiện
5. Tìm kiếm phương tiện
6. Thoát
=====================================
Nhập lựa chọn của bạn: ''').strip()
        match choice:
            case "1":
                manager.show_all()

            case "2":
                manager.add_vehicle()

            case "3":
                manager.update_vehicle()

            case "4":
                manager.delete_vehicle()

            case "5":
                manager.search_vehicle()

            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý phương tiện!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập 1-6")


main()
