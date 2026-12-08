from main import get_string

def count_vowels(func):
    def wrapper():
        result = func()

        vowels = "аеєиіїоуюяАЕЄИІЇОУЮЯ"
        count = 0

        for letter in result:
            if letter in vowels:
                count += 1

        print("Повернутий рядок:", result)
        print("Кількість голосних літер:", count)

    return wrapper


@count_vowels
def main():
    return get_string()


main()