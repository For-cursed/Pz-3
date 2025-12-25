class CaesarDescriptor:


    def __init__(self, shift=3):
        self.shift = shift
        self.private_name = None

    def __set_name__(self, owner, name):
        self.private_name = f'_{name}_cipher'

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        encrypted = getattr(obj, self.private_name, "")
        return self._caesar_decrypt(encrypted) if encrypted else ""

    def __set__(self, obj, value):
        encrypted = self._caesar_encrypt(str(value))
        setattr(obj, self.private_name, encrypted)

    def _caesar_encrypt(self, text):
        result = []
        for char in text:
            if 'A' <= char <= 'Z':
                base = ord('A')
                shifted = (ord(char) - base + self.shift) % 26 + base
                result.append(chr(shifted))
            elif 'a' <= char <= 'z':
                base = ord('a')
                shifted = (ord(char) - base + self.shift) % 26 + base
                result.append(chr(shifted))
            elif 'А' <= char <= 'Я':  # Кириллица заглавные
                base = ord('А')
                shifted = (ord(char) - base + self.shift) % 33 + base
                result.append(chr(shifted))
            elif 'а' <= char <= 'я':  # Кириллица строчные
                base = ord('а')
                shifted = (ord(char) - base + self.shift) % 33 + base
                result.append(chr(shifted))
            else:
                result.append(char)
        return ''.join(result)

    def _caesar_decrypt(self, text):
        result = []
        for char in text:
            if 'A' <= char <= 'Z':
                base = ord('A')
                shifted = (ord(char) - base - self.shift) % 26 + base
                result.append(chr(shifted))
            elif 'a' <= char <= 'z':
                base = ord('a')
                shifted = (ord(char) - base - self.shift) % 26 + base
                result.append(chr(shifted))
            elif 'А' <= char <= 'Я':
                base = ord('А')
                shifted = (ord(char) - base - self.shift) % 33 + base
                result.append(chr(shifted))
            elif 'а' <= char <= 'я':
                base = ord('а')
                shifted = (ord(char) - base - self.shift) % 33 + base
                result.append(chr(shifted))
            else:
                result.append(char)
        return ''.join(result)


class AtbashDescriptor:


    def __init__(self):
        self.private_name = None

    def __set_name__(self, owner, name):
        self.private_name = f'_{name}_cipher'

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        encrypted = getattr(obj, self.private_name, "")
        return self._atbash_decrypt(encrypted) if encrypted else ""

    def __set__(self, obj, value):
        encrypted = self._atbash_encrypt(str(value))
        setattr(obj, self.private_name, encrypted)

    def _atbash_encrypt(self, text):
        result = []
        for char in text:
            if 'A' <= char <= 'Z':
                base = ord('A')
                offset = ord(char) - base
                mirrored = 25 - offset
                result.append(chr(mirrored + base))
            elif 'a' <= char <= 'z':
                base = ord('a')
                offset = ord(char) - base
                mirrored = 25 - offset
                result.append(chr(mirrored + base))
            elif 'А' <= char <= 'Я':
                base = ord('А')
                offset = ord(char) - base
                mirrored = 32 - offset  # 32 = 'Я' - 'А'
                result.append(chr(mirrored + base))
            elif 'а' <= char <= 'я':
                base = ord('а')
                offset = ord(char) - base
                mirrored = 32 - offset
                result.append(chr(mirrored + base))
            else:
                result.append(char)
        return ''.join(result)

    def _atbash_decrypt(self, text):
        # Атбаш симметричен — шифрование == дешифрование
        return self._atbash_encrypt(text)



class SecretMessage:
    caesar_message = CaesarDescriptor(shift=3)
    atbash_message = AtbashDescriptor()


# --- Тестирование ---
if __name__ == "__main__":
    print("=== Шифр Цезаря ===")
    msg = SecretMessage()
    msg.caesar_message = "Hello, World! Привет, Мир!"
    print(f"Оригинал: 'Hello, World! Привет, Мир!'")
    print(f"Зашифровано (внутри): '{msg._caesar_message_cipher}'")
    print(f"Дешифровано (при чтении): '{msg.caesar_message}'")

    print("\n=== Шифр Атбаш ===")
    msg2 = SecretMessage()
    msg2.atbash_message = "Мама"
    print(f"Оригинал: 'Мама'")
    print(f"Зашифровано (внутри): '{msg2._atbash_message_cipher}'")
    print(f"Дешифровано (при чтении): '{msg2.atbash_message}'")

    # Проверка симметричности Атбаша
    test_text = "ABCxyzАБВабв"
    msg3 = SecretMessage()
    msg3.atbash_message = test_text
    decrypted = msg3.atbash_message
    print(f"\nПроверка Атбаша: '{test_text}' -> '{msg3._atbash_message_cipher}' -> '{decrypted}'")