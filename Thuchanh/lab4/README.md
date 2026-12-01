# Lab 4 – Trao đổi khóa Diffie–Hellman qua Socket

**Sinh viên thực hiện:** Lê Công Đạt  
**MSSV:** 1150080130  
**Lớp:** K11_CNPM2

## Nội dung thực hành

Bài lab mô phỏng quá trình trao đổi khóa Diffie–Hellman giữa Client và Server bằng Java Socket. Hai bên gửi giá trị công khai cho nhau rồi tự tính ra cùng một khóa bí mật chung.

## Cách chạy

1. Mở project Maven từ file `pom.xml` trong NetBeans.
2. Nếu dùng chức năng lưu lịch sử, chạy file `script.sql` trong SSMS và cấu hình kết nối SQL Server trong project.
3. Chạy Server trước, sau đó chạy Client và kết nối đến đúng địa chỉ, cổng của Server.
4. Thực hiện trao đổi khóa và kiểm tra khóa bí mật chung ở hai phía.

## Video demo
https://youtu.be/4Zq8t1DUOG4
