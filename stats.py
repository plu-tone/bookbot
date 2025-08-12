def get_num_words(text):
    separated_words = text.split()
    number_of_words = len(separated_words)
    return number_of_words

def get_num_characters(text):
    char_count = []
    for char in text:
        c = char.lower()
        if c.isalpha():
            isIndexed = False
            for element in char_count:
                if element.get("char") == c:
                    element["num"] += 1
                    isIndexed = True
            if isIndexed == False:
                char_count.append({"char":c, "num":1})
            
    return char_count

def sort_dict(character_list):
    return character_list["num"]
