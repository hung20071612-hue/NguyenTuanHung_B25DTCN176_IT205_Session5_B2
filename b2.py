students = [
[30,25,28],
[20,22,18],
[35,32,30]
]


for branch in range(len(students)):
    total_students = 0
    for classroom in range(len(students[branch])):
        total_students += students[branch][classroom]
    print(f"Chi nhánh {branch + 1}: {total_students} học viên")


# Việc đặt biến tích luỹ total_students ở ngoài vòng lặp sẽ làm nó cộng dồn cả những học viên được thống kê từ những hãng trước đấy vào hãng sau => gây sai lệch dữ liệu
# Sửa lại đúng: đặt đúng biến tích luỹ ở trước vòng lặp để duyệt các lớp trong branch 