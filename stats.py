import sys
def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
    return file_contents

def get_num_words(text):
    return len(text.split())

def get_dict():
    text = get_book_text(f"{sys.argv[1]}")
    words = text.lower()

    word_dict = {}
    for word in words:
        for sym in word:
            if sym in word_dict:
                word_dict[sym] += 1
            else:
                word_dict[sym] = 1
    return word_dict

def sort_on(word_dict: tuple[str,int]) -> int:
    return word_dict[1]

def chars_dict_to_sorted_list(word_dict: dict[str,int]) -> int:
    my_list = []
    for key in word_dict:
        my_list.append((key, word_dict[key]))
    sorted_list = sorted(my_list, reverse=True, key=sort_on)
    return sorted_list


#def main():
  #  text = get_book_text("books/frankenstein.txt")
   # num_words = get_num_words(text)
   # print(f"Found {num_words} total words")
#main()
