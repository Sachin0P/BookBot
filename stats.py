def get_book_text(path):
    with open(path) as f:
        content=f.read()
        return content
def count_number_words(path):
    content=get_book_text(path)
    content_list=content.split()
    num=len(content_list)
    print(f"Found {num} total words")
def count_number_of_Characters(path):
    content=get_book_text(path)
    dic={}
    content=content.lower()
    for i in content:
        if i not in dic:
            dic.update({i : 1})
        else:
            dic[i]=dic[i]+1
    lis=[]
    for i in dic :
        if i.isalpha():
            lis.append({"char" : i, "num": dic[i]})
    lis.sort(reverse=True , key=lambda d: d['num'])
    for i in lis:
        print(f"{i["char"]}: {i["num"]}")
            