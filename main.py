from stats import count_number_words,get_book_text,count_number_of_Characters
def get_book_text(path):
    with open(path) as f:
        content=f.read()
        return content
def main():
    path="books/frankenstein.txt"
    print("============ BOOKBOT ============ \nAnalyzing book found at books/frankenstein.txt... \n----------- Word Count ----------")
    count_number_words(path)
    # print("--------- Character Count -------")
    count_number_of_Characters(path)
    print("============= END ===============")
main()