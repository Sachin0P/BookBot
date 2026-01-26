def get_book_text(path):
    with open(path) as f:
        content=f.read()
        return content
def count_number_words(path):
    content=get_book_text(path)
    content_list=content.split()
    num=len(content_list)
    print(f"Found {num} total words")