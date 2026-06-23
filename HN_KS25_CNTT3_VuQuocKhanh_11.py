class TutoringClass:
    def __init__(
        self, id, name, teacher_name, tuition_fee, student_count, operating_cost
    ):
        self.id = id
        self.name = name
        self.teacher_name = teacher_name
        self.tuition_fee = tuition_fee
        self.student_count = student_count
        self.operating_cost = operating_cost
        self.total_revenue = 0
        self.revenue_type = ""

    def calculate_revenue(self):
        self.total_revenue = self.tuition_fee * self.student_count - self.operating_cost

    def classify_revenue(self):
        if self.total_revenue < 0:
            self.revenue_type = "Lỗ"
        elif self.total_revenue < 10000000:
            self.revenue_type = "Thấp"
        elif self.total_revenue < 30000000:
            self.revenue_type = "Ổn định"
        else:
            self.revenue_type = "Tốt"


class TutoringClassManager:
    def __init__(self):
        self.classes = []

    def add_class(self):

        while True:
            id = input("Nhập ID lớp học: ").strip()
            if id == "":
                print("Không được để trống")
            else:
                break

        while True:
            name = input("Nhập tên lớp học: ").strip()
            if name == "":
                print("Không được để trống")
            else:
                break

        while True:
            teacher_name = input("Nhập tên giáo viên lớp học: ").strip()
            if teacher_name == "":
                print("Không được để trống")
            else:
                break

        while True:
            try:
                tuition_fee = float(input("Nhập số học phí lớp học: ").strip())
                if tuition_fee <= 0:
                    print("Học phí phải lớn hơn hoặc bằng 0")
                else:
                    break
            except ValueError:
                print("Phải nhập số")

        while True:
            try:
                student_count = float(
                    input("Nhập số lượng sinh viên lớp học: ").strip()
                )
                if student_count < 0 or student_count > 100:
                    print("Số lượng sinh viên phải từ 0-100")
                else:
                    break
            except ValueError:
                print("Phải nhập số")

        while True:
            try:
                operating_cost = float(input("Nhập chi phí vận hành lớp học: ").strip())
                if operating_cost <= 0:
                    print("Học chi phí vận hành phải lớn hơn hoặc bằng 0")
                else:
                    break
            except ValueError:
                print("Phải nhập số")
        new_tutoring_class = TutoringClass(
            id, name, teacher_name, tuition_fee, student_count, operating_cost
        )
        new_tutoring_class.calculate_revenue()
        new_tutoring_class.classify_revenue()
        self.classes.append(new_tutoring_class)
        print("Thêm lớp học thành công!")

    def show_all(self):
        if not self.classes:
            print("Danh sách lớp học đang rỗng!")
        for c in self.classes:
            print(
                f"|{c.id:<6}|{c.name:<15}|{c.teacher_name:<15}|{c.tuition_fee:<12}|{c.student_count:<6}|{c.operating_cost:<12}|{c.total_revenue:<12}|{c.revenue_type:<10}|"
            )

    def update_class(self):
        update_id = input("Nhập ID lớp cần cập nhật: ").strip()
        for c in self.classes:
            if update_id == c.id:
                while True:
                    c.name = input("Nhập tên lớp học mới: ").strip()
                    if c.name == "":
                        print("Không được để trống")
                    else:
                        break

                while True:
                    c.teacher_name = input("Nhập tên giáo viên mới: ").strip()
                    if c.teacher_name == "":
                        print("Không được để trống")
                    else:
                        break

                while True:
                    try:
                        c.tuition_fee = float(
                            input("Nhập số học phí lớp học mới: ").strip()
                        )
                        if c.tuition_fee <= 0:
                            print("Học phí phải lớn hơn hoặc bằng 0")
                        else:
                            break
                    except ValueError:
                        print("Phải nhập số")

                while True:
                    try:
                        c.student_count = float(
                            input("Nhập số lượng sinh viên lớp học mới: ").strip()
                        )
                        if c.student_count < 0 or c.student_count > 100:
                            print("Số lượng sinh viên phải từ 0-100")
                        else:
                            break
                    except ValueError:
                        print("Phải nhập số")

                while True:
                    try:
                        c.operating_cost = float(
                            input("Nhập chi phí vận hành lớp học mới: ").strip()
                        )
                        if c.operating_cost <= 0:
                            print("Học chi phí vận hành phải lớn hơn hoặc bằng 0")
                        else:
                            break
                    except ValueError:
                        print("Phải nhập số")
                c.calculate_revenue()
                c.classify_revenue()
                print("Cập nhật lớp học thành công")
                return
        print("Không tìm thấy lớp học")

    def delete_class(self):
        delete_id = input("Nhập ID lớp cần xóa: ").strip()
        for c in self.classes:
            if delete_id == c.id:
                choice = (
                    input("Bạn có chắc muốn xóa lớp này không ? (Y/N): ")
                    .strip()
                    .upper()
                )
                if choice == "Y":
                    print("Xóa lớp học thành công")
                    self.classes.remove(c)
                    return
                elif choice == "N":
                    print("Bạn đã hủy thao tác xóa")
                    return
                else:
                    print("Lựa chọn không hợp lệ")
                    return
        print("Không tìm thấy lớp học")

    def search_class(self):
        search_input = input("Tìm kiếm lớp theo tên: ").strip()
        for c in self.classes:
            if search_input in c.name:
                print(
                    f"|{c.id:<6}|{c.name:<15}|{c.teacher_name:<15}|{c.tuition_fee:<12}|{c.student_count:<6}|{c.operating_cost:<12}|{c.total_revenue:<12}|{c.revenue_type:<10}|"
                )
            return
        print("Không tìm thấy lớp học phù hợp")


def main():
    main = TutoringClassManager()
    while True:
        choice = input("""
================ MENU ================
1. Hiển thị danh sách lớp học
2. Thêm lớp học mới
3. Cập nhật lớp học
4. Xóa lớp học
5. Tìm kiếm lớp học
6. Thoát
=====================================
Nhập lựa chọn của bạn: """)
        match choice:
            case "1":
                main.show_all()
            case "2":
                main.add_class()
            case "3":
                main.update_class()
            case "4":
                main.delete_class()
            case "5":
                pass
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý lớp học thêm!")
                break
            case _:
                print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()
