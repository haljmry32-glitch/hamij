film_library = [
    {"title": "Inception", "category": "خيال علمي", "rating": 8.8, "year": 2010},
    {"title": "Titanic", "category": "رومانسي", "rating": 7.9, "year": 1997},
    {"title": "The Dark Knight", "category": "أكشن", "rating": 9.0, "year": 2008},
    {"title": "The Conjuring", "category": "رعب", "rating": 7.5, "year": 2013},
    {"title": "Home Alone", "category": "كوميديا", "rating": 7.7, "year": 1990},
    {"title": "Interstellar", "category": "خيال علمي", "rating": 8.7, "year": 2014},
    {"title": "Joker", "category": "دراما", "rating": 8.4, "year": 2019},
    {"title": "Avengers", "category": "أكشن", "rating": 8.0, "year": 2019},
    {"title": "The Notebook", "category": "رومانسي", "rating": 7.8, "year": 2004},
    {"title": "Jumanji", "category": "مغامرة", "rating": 7.0, "year": 1995},
    {"title": "A Quiet Place", "category": "رعب", "rating": 7.5, "year": 2018},
    {"title": "The Matrix", "category": "خيال علمي", "rating": 8.7, "year": 1999},
    {"title": "Coco", "category": "مغامرة", "rating": 8.4, "year": 2017},
    {"title": "Superbad", "category": "كوميديا", "rating": 7.6, "year": 2007},
    {"title": "The Hangover", "category": "كوميديا", "rating": 7.7, "year": 2009}
]

categories = [
    "أكشن",
    "كوميديا",
    "رعب",
    "رومانسي",
    "خيال علمي",
    "مغامرة",
    "دراما"
]


def display_menu():
    print("\n" + "=" * 40)
    print("       نظام اقتراح الأفلام")
    print("=" * 40)
    print("1. عرض أنواع الأفلام")
    print("2. البحث عن أفلام مناسبة")
    print("3. عرض مكتبة الأفلام")
    print("4. الخروج")
    print("=" * 40)


def choose_categories():
    print("\nاختر الأنواع التي تفضل مشاهدتها:")

    for number, category in enumerate(categories, 1):
        print(f"{number}. {category}")

    print("0. الانتهاء من الاختيار")

    preferences = []

    while True:
        answer = input("\nاختر رقم النوع: ").strip()

        if answer == "0":
            break

        if answer.isdigit():
            number = int(answer)

            if 1 <= number <= len(categories):
                selected = categories[number - 1]

                if selected not in preferences:
                    preferences.append(selected)
                    print("تم اختيار:", selected)
                else:
                    print("هذا النوع مختار بالفعل.")
            else:
                print("الرقم غير موجود.")
        else:
            print("أدخل رقماً صحيحاً.")

    return preferences


def get_recommendations(preferences):
    results = []

    for film in film_library:
        if film["category"] in preferences:
            results.append(film)

    return sorted(
        results,
        key=lambda film: film["rating"],
        reverse=True
    )


def print_recommendations(results):
    if not results:
        print("\nلم يتم العثور على أفلام مناسبة.")
        return

    print("\n" + "=" * 40)
    print("       أفضل الأفلام المناسبة لك")
    print("=" * 40)

    for position, film in enumerate(results, 1):
        print(f"\nالترتيب: {position}")
        print("اسم الفيلم:", film["title"])
        print("التصنيف:", film["category"])
        print("سنة الإصدار:", film["year"])
        print("التقييم:", film["rating"], "/ 10")
        print("-" * 30)

    print("\nعدد النتائج:", len(results))


def display_library():
    print("\nقائمة مكتبة الأفلام")

    for film in film_library:
        print(
            f'{film["title"]} | '
            f'{film["category"]} | '
            f'{film["rating"]}/10'
        )


def main():
    while True:
        display_menu()

        option = input("أدخل اختيارك: ").strip()

        if option == "1":
            print("\nأنواع الأفلام المتاحة:")
            for category in categories:
                print("-", category)

        elif option == "2":
            preferences = choose_categories()

            if preferences:
                results = get_recommendations(preferences)
                print_recommendations(results)
            else:
                print("\nلم تختر أي نوع من الأفلام.")

        elif option == "3":
            display_library()

        elif option == "4":
            print("\nشكراً لاستخدام النظام.")
            print("نتمنى لك مشاهدة ممتعة!")
            break

        else:
            print("\nاختيار غير صحيح، حاول مرة أخرى.")


if __name__ == "__main__":
    main()