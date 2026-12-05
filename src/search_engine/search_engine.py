def search(docs:list, word:str) -> list[str]:
    result = []
    for doc in docs:
        doc_words = doc['text'].split()
        if word in set(doc_words):
            result.append(doc['id'])
    return result