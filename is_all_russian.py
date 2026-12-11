class Is_all_russian:

    def is_all_russian(self, text):
        for char in text:
            if char.isalpha() and char.lower() not in 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя':
                return False
        return True