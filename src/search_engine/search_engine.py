def search(docs:list, word:str) -> list[str]:
    result = []
    for doc in docs:
        doc_words = doc['text'].split()
        normalize_words = normalize(doc_words)
        normalize_word = normalize([word])

        if normalize_word in normalize_words:
            result.append(doc['id'])
    return result

def normalize(words:list) -> set:
    print('words', words)
    result = []
    return result

'''
token = 'pint!'
term = ''.join(re.findall(r'\w+', token)).lower()  # 'pint'
'''