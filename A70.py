def words_match(words):
    chr = 0
    lst = []
    for word in words:
     if len(word) > 1 and word[0] == word[-1]:
        chr += 1
        lst.append(word)
    print("list of the words that are mathching are " , lst)
    return chr
count = words_match(["thougt" , "victor" , "ease" , "Hight" , "define"])
print("The total number of words that have passed are " , count)