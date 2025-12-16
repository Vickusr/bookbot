from stats import get_num_words,character_count,sort_character_count
import sys


def get_book_text(filepath:str)->str:
    with open(filepath,'r',encoding='utf-8') as f:
        return f.read()



def main(path):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    book_content = get_book_text(path)
    print("----------- Word Count ----------")
    get_num_words(book_content)
    print("--------- Character Count -------")
    character_counts = character_count(book_content)
    sort_character_count(character_counts)
    print("============= END ===============")

    # print(book_content)


if __name__ == "__main__":

    if len(sys.argv) <=1:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        main(sys.argv[1])