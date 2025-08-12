from stats import get_num_words, get_num_characters, sort_dict
import sys

def get_book_text(path_to_file):
    with open(path_to_file, encoding="utf-8") as f:
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        file_path = sys.argv[1]
        file_contents = get_book_text(file_path)
        number_of_words = get_num_words(file_contents)
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at books/frankenstein.txt...")
        print("----------- Word Count ----------")
        print(f"Found {number_of_words} total words")
        print("--------- Character Count -------")
        character_list = get_num_characters(file_contents)
        character_list.sort(reverse=True, key=sort_dict)
        for element in character_list:
            print(f"{element.get('char')}: {element.get('num')}")
        print("============= END ===============")

main()

