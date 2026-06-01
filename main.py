# 1.phân tích và thiết kế giải pháp:
# - input: tên tài khoản, tiêu đề, mô tả, chuỗi hashtag (string) và lựa chọn menu (string ép sang int).
# - output: dữ liệu chuẩn hóa, thống kê số liệu và thông báo lỗi.
# - thiết kế luồng xử lý:
#   + khởi tạo các biến lưu trữ (tên, tiêu đề, mô tả, mảng hashtag) ở ngoài vòng lặp while true để các chức năng có thể chia sẻ dữ liệu cho nhau.
#   + xử lý bẫy menu (bẫy 3 và 4): nhận input dạng chuỗi, dùng hàm isdigit() để kiểm tra xem có phải là số không (loại trừ chữ, ký tự lạ). nếu là số thì ép kiểu sang int và kiểm tra khoảng 1-5.
#   + chức năng 1 (nhập và thống kê): dùng while true ôm lấy phần nhập tên và mô tả. dùng len(biến.strip()) == 0 để bắt bẫy 1 và bẫy 2 (không cho nhập rỗng). đếm số từ của mô tả bằng len(split()). tách mảng hashtag bằng split(",") và làm sạch.
#   + chức năng 2 (chuẩn hóa tên): dùng f-string ghép ký tự "@" với chuỗi tên đã gọi hàm strip() và lower().
#   + chức năng 3 (kiểm tra hashtag): dùng if-elif liên hoàn. kiểm tra độ dài, dùng startswith("#") để check ký tự đầu, toán tử "in" để tìm khoảng trắng. phần đuôi sau dấu thăng cắt bằng slicing [1:], xóa dấu gạch dưới bằng replace("_", "") rồi gọi isalnum() để đảm bảo không có ký tự đặc biệt. hợp lệ thì append vào mảng.
#   + chức năng 4 (tìm và thay thế): dùng toán tử "in" để check từ khóa có trong mô tả không. nếu có, dùng count() đếm số lần, dùng replace() để thay thế rồi gán ngược lại vào biến mô tả để lưu thay đổi.
#   + chức năng 5: in thông báo và dùng break bẻ gãy vòng lặp menu.


# 2.code
while True:
    print("------Hệ thống quảng lý nội dung tik tok------")
    print("1. Nhập và phân tích thông tin video")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra tính hợp lệ của hashtag")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình!")
    print("----------------------------------------------")
    choice = input("Nhập lựa chọn của bạn: ")
    match choice:
        case "1":
            account_name = input("Nhập tên tài khoảng:")
            title = input("Nhập vào tiêu đề: ")
            description = input("Nhập vào mô tả:")
            list_hashtag = input("Nhập vào danh sách hashtag: ")
            print(f"tên tài khoản: {account_name.strip()}")
            print(f"tiêu đề: {title.title().strip()}")
            print(f"Mô tả: {description.strip()}")
            print(f"Độ dài video: {len(description)}")
            cout_space = description.count(" ")
            print(f"Số lượng từ trong mô tả: {cout_space + 1}")
            temp_list = list_hashtag.split(",")
            new_list_hashtag = "".join(temp_list)
            print(f"Danh sách hashtag sau khi chuẩn hóa khoảng trắng: {list_hashtag.strip()}")
            count_hashtag = list_hashtag.split()
            print(f"số lượng hashtag: {len(count_hashtag)}")
            print(f"Mô tả video chuyển thành chữ thường {description.lower()}")
            print(f"Mô tả video chuyển thành chữ hoa {description.upper()}")           
        case "2":
            print(f"Tên tài khoản ban đầu: {account_name}")
            print(f"Tên tài khoản được chuẩn hóa: {"@" + account_name.lower()}")
        case "3":
            new_hashtag = input("Nhập vào hashatg mới: ")
            if (new_hashtag == 0):
                print("Không được rỗng!")
            elif (not new_hashtag.startswith("#")):
                print("Phải bắt đầu bằng dấu #")
            elif (" " in new_hashtag):
                print("Không được chứa khoảng trắng")
            elif (len(new_hashtag) < 2):
                print("hashtag không được bé hơn 2 kí tự")
            else:
                print("hashtag hợp lệ!")
                list_hashtag = list_hashtag + new_hashtag
                print(f"danh sách hashtag mới {list_hashtag}")
        case "4":
            find_word = input("Nhập vào từ khóa cần tìm: ")
            replace_word = input("Nhập vào từ khóa cần thay thế: ")
            count_word = description.count(find_word.lower())
            if (count_word > 0):
                description = description.replace(find_word, "Từ mới")
                print(f"Mô tả sau khi thay thế: {description}")
            print(f"Số lượng từ tìm được là: {description.count(find_word)}")
        case "5":
            print("Đã thoát chương trình!!!")
            break
        case _:
            print("Lựa chọn không hợp lệ!!! Vui lòng nhập lại")