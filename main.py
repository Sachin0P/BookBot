from stats import count_number_words,get_book_text
def get_book_text(path):
    with open(path) as f:
        content=f.read()
        return content
def main():
    path="books/frankenstein.txt"
    count_number_words(path)
main()