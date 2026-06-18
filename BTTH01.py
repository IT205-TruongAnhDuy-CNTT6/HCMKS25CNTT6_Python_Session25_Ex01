class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, number, name):
        self.__account_number = number
        self.account_name = name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, name):
        self.__account_name = name.strip().upper()

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        cls.transaction_fee = new_fee

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền nạp phải lớn hơn 0!")
            return

        self.__balance += amount
        print("Nạp tiền thành công!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền rút phải lớn hơn 0!")
            return

        total = amount + self.transaction_fee

        if self.__balance < total:
            print("Số dư tài khoản không đủ!")
            return

        self.__balance -= total
        print("Rút tiền thành công!")

    def display_info(self):
        print(f"Tên ngân hàng : {self.bank_name}")
        print(f"Số TK         : {self.__account_number}")
        print(f"Chủ tài khoản : {self.account_name}")
        print(f"Số dư         : {self.balance:,} VNĐ")


def main():
    current_account = None
    while True:
        print("""
===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
""")
        choice = input("Chọn chức năng (1-6): ")
        match choice:
            case "1":
                while True:
                    acc_number = input("Nhập số TK: ")
                    acc_name = input("Nhập tên chủ TK: ")
                    if BankAccount.validate_account_number(acc_number):
                        current_account = BankAccount(
                            acc_number,
                            acc_name
                        )
                        print("Mở tài khoản thành công!")
                        break
                    print("Số TK không hợp lệ!")

            case "2":
                if current_account is None:
                    print("Chưa có tài khoản!")
                else:
                    current_account.display_info()

            case "3":
                if current_account is None:
                    print("Chưa có tài khoản!")
                    continue
                action = input(
                    "Chọn (nạp/rút): "
                ).strip().lower()
                amount = float(input("Nhập số tiền: "))
                match action:
                    case "nạp":
                        current_account.deposit(amount)

                    case "rút":
                        current_account.withdraw(amount)

                    case _:
                        print("Lựa chọn không hợp lệ!")
                        continue
                print(
                    f"Số dư mới: {current_account.balance:,.0f} VNĐ"
                )

            case "4":
                if current_account is None:
                    print("Chưa có tài khoản!")
                    continue
                new_name = input("Nhập tên mới: ")
                current_account.account_name = new_name
                print("Cập nhật thành công!")

            case "5":
                fee = int(
                    input("Nhập phí giao dịch mới: ")
                )
                BankAccount.update_transaction_fee(fee)
                print(
                    f"Đã cập nhật phí giao dịch thành {fee:,} VNĐ"
                )

            case "6":
                print("Cảm ơn bạn đã sử dụng chương trình!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()