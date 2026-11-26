# 나만의 독서 기록 및 독서 목표 관리 프로그램
# 사용 기술: 함수, 리스트, 딕셔너리, 조건문, 반복문

books = []


def add_book(books):
    """사용자에게 책 정보를 입력받아 독서 목록에 추가한다."""
    print("\n[독서 기록 추가]")
    title = input("책 제목: ").strip()
    author = input("작가: ").strip()
    genre = input("장르: ").strip()

    if title == "" or author == "" or genre == "":
        print("책 제목, 작가, 장르는 비워 둘 수 없습니다.")
        return

    while True:
        try:
            rating = float(input("별점(0~5): "))
            if 0 <= rating <= 5:
                break
            print("별점은 0부터 5 사이로 입력해 주세요.")
        except ValueError:
            print("별점은 숫자로 입력해 주세요.")

    book = {
        "title": title,
        "author": author,
        "genre": genre,
        "rating": rating
    }
    books.append(book)
    print("'" + title + "' 도서 기록을 추가했습니다.")


def show_books(books):
    """등록된 모든 책의 정보를 출력한다."""
    print("\n[전체 독서 목록]")
    if len(books) == 0:
        print("등록된 독서 기록이 없습니다.")
        return

    for number, book in enumerate(books, start=1):
        print(str(number) + ". " + book["title"])
        print("   작가:", book["author"])
        print("   장르:", book["genre"])
        print("   별점:", book["rating"])


def search_book(books):
    """입력한 책 제목과 일치하는 독서 기록을 검색한다."""
    print("\n[책 제목 검색]")
    keyword = input("검색할 책 제목: ").strip().lower()

    found = False
    for book in books:
        if keyword in book["title"].lower():
            print("책 제목:", book["title"])
            print("작가:", book["author"])
            print("장르:", book["genre"])
            print("별점:", book["rating"])
            found = True

    if not found:
        print("검색한 책을 찾을 수 없습니다.")


def analyze_genre(books):
    """장르별로 등록된 책의 권수를 계산해 출력한다."""
    print("\n[장르별 독서 분석]")
    if len(books) == 0:
        print("분석할 독서 기록이 없습니다.")
        return

    genre_count = {}
    for book in books:
        genre = book["genre"]
        if genre in genre_count:
            genre_count[genre] += 1
        else:
            genre_count[genre] = 1

    for genre, count in genre_count.items():
        print(genre + ":", count, "권")


def calculate_average(books):
    """등록된 책의 별점 평균을 계산해 반환한다."""
    if len(books) == 0:
        return 0

    total = 0
    for book in books:
        total += book["rating"]

    return total / len(books)


def check_goal(books, goal):
    """현재 독서 권수와 목표 권수를 비교해 달성 여부를 출력한다."""
    count = len(books)
    print("\n[독서 목표 확인]")
    print("독서 목표:", goal, "권")
    print("현재 독서:", count, "권")

    if count >= goal:
        print("독서 목표를 달성했습니다!")
    else:
        print("목표까지", goal - count, "권 남았습니다.")


def show_report(books, goal):
    """독서 현황과 목표 달성 여부를 종합적으로 출력한다."""
    count = len(books)

    print("\n========== 독서 보고서 ==========")
    print("총 독서 권수:", count, "권")
    print("평균 별점:", round(calculate_average(books), 2))
    print("독서 목표:", goal, "권")
    print("현재 독서:", count, "권")

    if count >= goal:
        print("독서 목표를 달성했습니다.")
    else:
        print("목표까지", goal - count, "권 남았습니다.")

    print("================================")


# 프로그램 시작
print("나만의 독서 기록 및 독서 목표 관리 프로그램")
while True:
    try:
        reading_goal = int(input("이번 독서 목표 권수를 입력하세요: "))
        if reading_goal >= 0:
            break
        print("목표 권수는 0 이상으로 입력해 주세요.")
    except ValueError:
        print("목표 권수는 정수로 입력해 주세요.")

while True:
    print("\n========== 메뉴 ==========")
    print("1. 독서 기록 추가")
    print("2. 독서 목록 조회")
    print("3. 책 제목 검색")
    print("4. 장르별 독서 분석")
    print("5. 평균 별점 계산")
    print("6. 독서 목표 확인")
    print("7. 종합 독서 보고서")
    print("8. 프로그램 종료")

    menu = input("원하는 메뉴 번호를 선택하세요: ").strip()

    if menu == "1":
        add_book(books)
    elif menu == "2":
        show_books(books)
    elif menu == "3":
        search_book(books)
    elif menu == "4":
        analyze_genre(books)
    elif menu == "5":
        print("평균 별점:", round(calculate_average(books), 2))
    elif menu == "6":
        check_goal(books, reading_goal)
    elif menu == "7":
        show_report(books, reading_goal)
    elif menu == "8":
        print("프로그램을 종료합니다.")
        break
    else:
        print("잘못된 선택입니다. 1부터 8까지 입력해 주세요.")
