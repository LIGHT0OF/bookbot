import sys
from stats import chars_dict_to_sorted_list, get_dict, get_book_text, get_num_words
def print_report(book_path, word_count, sorted_list):

    print(f"""============ BOOKBOT ============
    Analyzing book found at {book_path}
    ----------- Word Count ----------
    Found {word_count} total words
    --------- Character Count -------""")
    for touple in sorted_list:
        if touple[0].isalpha():
            print(f"{touple[0]}: {touple[1]}")
    print("============= END ===============")
arguments = len(sys.argv)
if arguments < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
else:
    book_path = sys.argv[1]
text = get_book_text(book_path)
word_count = get_num_words(text)
word_dict = get_dict()
sorted_list = chars_dict_to_sorted_list(word_dict)

print_report(book_path,word_count,sorted_list)
