from abc import ABC, abstractmethod
class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000
    def __init__(self, emp_code, name):
        self.emp_code = emp_code
        self.name = name
        self.__working_hours = 0
    @property
    def working_hours(self):
        return self.__working_hours
    @property
    def name(self):
        return self._name 
    @name.setter
    def name(self,value):
        if not value.strip():
            raise ValueError("Tên ko được trống")
        else:
            self._name = " ".join(value.strip().upper().split())
    def _add_working_hours(self,hours):
        if hours <= 0:
            raise ValueError("Số liệu cập nhân ko nhỏ hơn 0")
        self.__working_hours += hours
    @abstractmethod
    def calculate_salary(self):
        pass
    @abstractmethod
    def update_kpi(self,progress):
        pass
    def __add__(self,other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours
    def __lt__(self,other):
        if not isinstance(other,BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours
    @classmethod
    def update_base_salary_rate(cls,new_rate):
        cls.base_salary_rate = new_rate
    @staticmethod
    def validate_emp_code(code):
        return code.startswith("RKE") and len(code) == 10
class Lecturer(BaseEmployee):
    def __init__(self,emp_code,name):
        super().__init__(emp_code,name)
        self.slot_tech = 0
        self.kpi_pro = 0
    def conduct_class(self):
        self.slot_tech += 1
        self._add_working_hours(2)
    def update_kpi(self,progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật ko đc nhỏ hơn 0")
        self.kpi_pro = progress
    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + self.slot_tech * 500000
class AdmissionStaff(BaseEmployee):
    def __init__(self,emp_code,name):
        super().__init__(emp_code,name)
        self.revenue_generated = 0
        self.kpi_target = 100000000
    def update_kpi(self,progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật luôn nhỏ hơn 0")
        self.revenue_generated += progress
    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + self.revenue_generated * 0.05
class HybridManager(Lecturer,AdmissionStaff):
    def __init__(self,emp_code,name):
        super().__init__(emp_code,name)
        self.revenue_generated = 0
        self.kpi_target = 100000000
    def update_kpi(self,progress):
        if progress <= 0:
            raise ValueError("Số liễu cập nhật ko đc nhỏ hơn 0")
        self.revenue_generated += progress
    def calculate_salary(self):
        base_salary = self.working_hours * self.base_salary_rate
        teach_bonus = self.slot_tech * 500000
        commit = self.revenue_generated * 0.05
        return base_salary + teach_bonus + commit
class BankCorporate:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee.emp_code}.")
class EmployeeFactory:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống TCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee.emp_code}.")
def excute_pay(payment_system,employee,amount):
    try:
        payment_system.transfer_salary(employee,amount)
    except AttributeError:
        print("Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật")
employees = []
current_employee = None
def main():
    global current_employee
    while True:
        print("""===== RIKKEI EDUCATION HR SIMULATOR PRO =====
1. Tuyển dụng nhân sự mới (Chọn loại hợp đồng nhân sự)
2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)
3. Ghi nhận công nhật & Cập nhật KPI (Tính đa hình)
4. Tổng hợp quỹ lương và ngân sách chi trả
5. Kiểm tra gộp giờ làm việc & So sánh hiệu suất (Overloading)
6. Giải ngân lương qua Cổng thanh toán đối tác (Duck Typing)
7. Thoát chương trình
==============================================""")
        choice = input("Chọn chức năng (1-7): ")
        match choice:
            case "1":
                while True:
                    print("\n--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
                    print("1. Lecturer")
                    print("2. Admission Staff")
                    print("3. Hybrid Manager")
                    print("4. Quay lại menu chính")
                    sub_choice = input("Chọn loại nhân sự (1-3): ")
                    if not BaseEmployee.validate_emp_code(emp_code):
                        print("Mã nhân sự ko hợp lệ(Phải gồm 10 ký tự và bắt đầu bằng RKE)")
                        continue
                    match sub_choice:
                        case "1":
                            employee = Lecturer(emp_code,name)
                            print("Tuyển dụng Giảng viên thành công")
                        case "2":
                            employee = AdmissionStaff(emp_code,name)
                            print("Tuyển dụng Nhân viên thành công")
                        case "3":
                            employee = HybridManager(emp_code,name)
                            print("Tuyển dụng Hybrid Manager thành công")
                        case "4":
                            print("Quay trở về menu")
                            break
                        case _:
                            print("Lựa chọn ko hợp lệ")
                            continue
                    emp_code = input("Nhập mã nhân sự có 10 ký tự: ")
                    name = input("Nhập họ và tên: ")
                    employees.append(employee)
                    current_employee = employee
                    print(f"Tên nhân sự {current_employee.name}")
            case "2":
                if not current_employee:
                    print("Chưa có nhân sự nào")
                else:
                    print(f"\n--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
                    print(f"""
                    Loại: {type(current_employee).__name__}
                    Tổ chức: {current_employee.company_name}
                    Mã: {current_employee.emp_code}
                    Tên: {current_employee.name}
                    Giờ làm việc: {current_employee.working_hours}
                    """)
                    if isinstance(current_employee,Lecturer):
                        print(f"Số ca dạy:{current_employee.slot_tech}")
                    if isinstance(current_employee,(AdmissionStaff,HybridManager)):
                        print(f"Doanh thu: {current_employee.revenue_generated:,.0f} VND")
                    print(f"\nMRO:")
                    for cls in type(current_employee).mro():
                        print(cls.__name__)
            case "3":
                if not current_employee:
                    print("Chưa có nhân sự nào")
                    continue
                while True:
                    print(f"""--- DOANH THU $ CẬP NHẬT KPI
                    1.Ghi nhận giờ làm việc
                    2.Cập nhật KPI/Doanh số
                    3.Quay về menu chính
                    """)
                    choice_acp = input("Chọn tác vụ (1-2): ")
                    match choice_acp:
                        case "1":
                            if isinstance(current_employee, (Lecturer,HybridManager)):
                                current_employee.conduct_class()
                                print(f""" Ghi nhận thành công
                                Số ca hiện tại: {current_employee.slot_tech}
                                """)
                            else:
                                print("Chức năng chỉ dành cho Lecturer hoặc Hybrid Manager")
                        case "2":
                            value = float(input("Nhập giá trị KPI / Doanh số: "))
                            current_employee.update_kpi(value)
                            print("Cập nhật KPI thành công")
                        case "3":
                            print("Quay lại menu chính")
                            break
                        case _:
                            print("Lựa chọn ko hợp lệ")
                            continue
            case "4":
                if not current_employee:
                    print("Chưa có nhân sự nào")
                    continue
                salary = current_employee.calculate_salary()
                print("\n--- CHI TIẾT QUỸ LƯƠNG ---")
                print(f"Nhân sự: {current_employee.name}")
                print(f"Tổng lương: {salary:,.0f} VND")

            case "5":
                if len(employees) < 2:
                    print("Cần ít nhất 2 nghiệp vụ")
                    continue
                print("\n --- DANH SÁCH NHÂN SỰ ---")
                for i,emp in enumerate(employees):
                    print(f"{i}. {emp.emp_code} - {emp.name}")
                try:
                    idx = int(input("Chọn nhân sự đối ứng: "))
                    other = employees[idx]
                except (ValueError, IndexError):
                    print("Lựa chọn không hợp lệ")
                    continue
                try:
                    print(f"Kết quả so sánh: {current_employee < other}")
                    print(f"Kết quả tổng hợp: {current_employee + other} giờ")
                except TypeError:
                    print("Dữ liệu ko hợp lệ")
            case "6":
                if not current_employee:
                    print("Chưa có nhân sự nào")
                    continue
                print("""\n --- CỔNG THANH TOÁN ĐỐI TÁC ---
                1.VietcomBank
                2.TechcomBank
                3.Thoát
                """)
                choice_val = input("Nhập lựa chọn (1-3): ")
                match choice_val:
                    case "1":
                        servicer = BankCorporate()
                    case "2":
                        servicer = EmployeeFactory()
                    case "3":
                        print("Quay lại menu")
                        continue
                    case _:
                        print("Lựa chọn ko hợp lệ")
                        continue
                salary = current_employee.calculate_salary()
                excute_pay(servicer, current_employee, salary)
            case "7":
                print("Thoát chương trỉnh")
                break
            case _:
                print("Lựa chọn ko hợp lệ")  
                continue  
if __name__ == "__main__":
    main()