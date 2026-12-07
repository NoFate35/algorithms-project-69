import re


def search(docs:list, word:str) -> list[str]:
    result = []
    for doc in docs:
        doc_words = doc['text'].split()
        normalize_words = normalize(doc_words)
        term = normalize([word])
        print('term', term, 'normalize_words', normalize_words, term in normalize_words)
        if term & normalize_words:
            result.append(doc['id'])
            
    return result

def normalize(words: list) -> set:
    result = []
    for token in words:
        term = ''.join(re.findall(r'\w+', token)).lower()
        result.append(term)
    return set(result)