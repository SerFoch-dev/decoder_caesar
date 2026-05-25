def caesar_decrypt(text, shift, language):
    result = ""
    
    if language == 'ru':
        lower_alphabet = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'
        upper_alphabet = 'АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
    elif language == 'en':
        lower_alphabet = 'abcdefghijklmnopqrstuvwxyz'
        upper_alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    else:
        return "Ошибка: неподдерживаемый язык"
    
    for char in text:
        if char in lower_alphabet:
            index = lower_alphabet.index(char)
            new_index = (index + shift) % len(lower_alphabet)
            result += lower_alphabet[new_index]
        elif char in upper_alphabet:
            index = upper_alphabet.index(char)
            new_index = (index + shift) % len(upper_alphabet)
            result += upper_alphabet[new_index]
        else:
            result += char
    
    return result

def main():
    print("=" * 30)
    print("CAESAR DECODER")
    print("=" * 30)
    
    while True:
        print("\nВыберите язык / Choose language:")
        print("1 - Русский (Russian)")
        print("2 - English")
        language_choice = input("Ваш выбор / Your choice: ").strip()
        
        if language_choice == '1':
            language = 'ru'
            lang_name = "русском"
            break
        elif language_choice == '2':
            language = 'en'
            lang_name = "английском"
            break
        else:
            print("Ошибка! Пожалуйста, выберите 1 или 2.")
    
    print(f"\nВведите текст, зашифрованный шифром Цезаря на {lang_name} языке:")
    encrypted_text = input("> ").strip()
    
    if not encrypted_text:
        print("Ошибка: текст не может быть пустым!")
        return
    
    print("\n" + "=" * 60)
    
    for shift in range(-42, 43):
        decrypted_text = caesar_decrypt(encrypted_text, shift, language)
        print(f"({shift}): {decrypted_text}")
    
    print("=" * 60)
    print("\nПрограмма завершила перебор всех сдвигов от -42 до 42.")

if __name__ == "__main__":
    main()