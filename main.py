# (1) Phân tích và thiết kế giải pháp

# Input

# Người dùng nhập:

# * Số lượng chi nhánh
# * Số học viên đi học của từng lớp

# Kiểu dữ liệu:

# * `int`

# Mỗi chi nhánh có:

# * 2 lớp học

# ---

# Output

# Hệ thống in:

# * Trạng thái lớp học
# * Hoặc thông báo lỗi nếu dữ liệu không hợp lệ

# Ví dụ:

# ```text id="md5tr0"
# Chi nhánh 1 - Lớp 1: Lớp học ổn định
# ```

# ---

# # Edge Cases

# ## Bẫy 1 — Số học viên âm

# Nếu:

# ```python id="jlwm1v"
# student_count < 0
# ```

# Hiển thị:

# ```text id="u7q1j5"
# So hoc vien khong hop le. Vui long nhap lai.
# ```

# → Yêu cầu nhập lại.

# ---

# ## Bẫy 2 — Lớp vắng toàn bộ

# Nếu:

# ```python id="2p5nvh"
# student_count == 0
# ```

# Hiển thị:

# ```text id="v5t2b5"
# Lop vang toan bo. Bo qua kiem tra trang thai.
# ```

# → Không đánh giá lớp học.

# ---

# # Giải pháp

# * Dùng vòng lặp `for`

#   * Duyệt từng chi nhánh
#   * Duyệt 2 lớp học

# * Dùng vòng lặp `while`

#   * Kiểm tra nhập dữ liệu hợp lệ

# * Dùng `if`

#   * Đánh giá trạng thái lớp học

# ---

branch_count = int(input("Nhap so luong chi nhanh: "))

# Duyet tung chi nhanh
for branch in range(1, branch_count + 1):

    print(f"\nChi nhanh {branch}:")

    # Moi chi nhanh co 2 lop
    for classroom in range(1, 3):

        # Kiem tra du lieu hop le
        while True:

            student_count = int(
                input(
                    f"Nhap so hoc vien di hoc cua lop {classroom}: "
                )
            )

            # Edge Case 1
            if student_count < 0:
                print(
                    "So hoc vien khong hop le. Vui long nhap lai."
                )

            else:
                break

        # Edge Case 2
        if student_count == 0:
            print(
                "Lop vang toan bo. Bo qua kiem tra trang thai."
            )
            continue

        # Danh gia trang thai lop hoc
        if student_count >= 20:
            status = "Lop hoc on dinh"

        else:
            status = "Lop can duoc nhac nho theo doi"

        # In ket qua
        print(
            f"Chi nhanh {branch} - "
            f"Lop {classroom}: {status}"
        )
