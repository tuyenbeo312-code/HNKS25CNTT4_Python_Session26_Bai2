from abc import ABC, abstractmethod

class Hero(ABC):
    """
    Lớp trừu tượng đại diện cho khuôn mẫu của mọi Tướng trong game.
    """
    @abstractmethod
    def use_ultimate(self):
        pass

class Mage(Hero):
    """
    Lớp đại diện cho hệ tướng Pháp Sư.
    """
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

class Assassin(Hero):
    """
    Lớp đại diện cho hệ tướng Sát Thủ.
    Đã sửa lỗi: Ghi đè đúng hàm use_ultimate thay vì tạo hàm stealth_kill.
    """
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

# --- KỊCH BẢN CHẠY GAME ---
def main():
    print("--- LOADING TRẬN ĐẤU ---")
    team_heroes = [Mage(), Assassin()] 
    print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

    print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
    for hero in team_heroes:
        hero.use_ultimate()

if __name__ == "__main__":
    main()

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
