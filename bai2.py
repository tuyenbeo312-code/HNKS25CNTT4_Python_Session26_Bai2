# Lớp cha: Khuôn mẫu Tướng (Không dùng ABC)
class Hero:
    def use_ultimate(self):
        raise NotImplementedError("Lớp con bắt buộc phải có chiêu cuối use_ultimate!")


# Lớp con 1: Pháp Sư
class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")


# Lớp con 2: Sát Thủ (Đã sửa)
class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")


# --- KỊCH BẢN ---
print("--- LOADING TRẬN ĐẤU ---")
team_heroes = [Mage(), Assassin()]
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
for hero in team_heroes:
    hero.use_ultimate()


# Vòng lặp for hero in team_heroes: hero.use_ultimate() thể hiện tính chất Đa hình (Polymorphism) trong Python như thế nào?
# thể hiện ở chỗ dùng chung một tên hàm nhưng gọi với các đối tượng khác nhau => ra các kết quả khác nhau

# Với đoạn code cũ (không dùng thư viện abc), đối tượng Assassin vẫn được tạo ra thành công và đưa vào mảng trận đấu.
# Game chỉ văng lỗi NotImplementedError vào đúng khoảnh khắc nào? Tại sao việc báo lỗi muộn như vậy lại là thảm họa đối với trải nghiệm người chơi?
# lỗi sẽ văng ra vào khoảnh khắc vòng lặp for hero in team_heroes: hero.use_ultimate() bắt đầu thực thi
# việc báo lỗi muộn như vậy sẽ làm cho người chơi không biết tướng mình chọn có bị lỗi hay không cho đến khi vào trận đấu

# Khi bạn import và sử dụng module abc (Abstract Base Classes) kèm decorator @abstractmethod cho lớp Hero,
# nếu lớp Assassin vẫn ngoan cố không ghi đè hàm use_ultimate(), thì lỗi sẽ văng ra vào thời điểm nào? (Lúc loading ván đấu hay lúc giao tranh?).
# lỗi sẽ văng ra vào khoảnh khắc tạo đối tượng Assassin => lúc loading ván đấu

# Nguyên lý Fail Fast (Thất bại nhanh/Báo lỗi sớm) được thể hiện như thế nào khi chúng ta áp dụng Abstract Base Classes vào kiến trúc Game?
# giúp developer phát hiện sớm lỗi
