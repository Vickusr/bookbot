def get_num_words(text:str):

    split_words = text.split()
    num_words = len(split_words)

    print(f"Found {num_words} total words")

def character_count(text:str):
    split_words = text.split()
    char_dict = {}
    for word in split_words:
        for char in word.lower():

            char_count = char_dict.get(char, 0)
            char_dict[char] = char_count + 1
    # print(char_dict)
    return char_dict

def sort_character_count(char_count:dict):

    char_list = []
    for char, count in char_count.items():
        char_list.append({"character": char, "count": count})

    char_list.sort(key=lambda x: x["count"], reverse=True)


    for char in char_list:
        print(f"{char['character']}: {char['count']}")
