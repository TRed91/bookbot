from stats import count_words, get_character_counts, sort_char_count
import sys

def get_book_txt(filepath : str) -> str:
    with open(filepath) as file:
        return file.read()

def main():
    
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    PATH = sys.argv[1]

    text = get_book_txt(PATH)

    word_count = count_words(text)

    character_dict = get_character_counts(text)

    sorted_chars = sort_char_count(character_dict)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {PATH}")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for char_dic in sorted_chars:
        char = char_dic["char"]
        num = char_dic["num"]
        if char.isalpha():
            print(f"{char}: {num}")
    print("============= END ===============")


main()