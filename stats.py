def count_words(text : str) -> int:
    words = text.split()
    return len(words)

def get_character_counts(text : str) -> dict:
    chars_dict = {}

    for char in text:
        char = char.lower()
        if char in chars_dict:
            chars_dict[char] += 1
        else:
            chars_dict[char] = 1

    return chars_dict

def sort_by_num(dict):
    return dict["num"]

def sort_char_count(chars : dict) -> list:
    sorted = []

    for key in chars:
        char_dict = {}
        char_dict["char"] = key
        char_dict["num"] = chars[key]
        sorted.append(char_dict)

    sorted.sort(reverse=True, key=sort_by_num)

    return sorted
