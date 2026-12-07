import re


def search(docs:list, word:str) -> list[str]:
    result = []
    for doc in docs:
        doc_words = doc['text'].split()
        normalize_words = normalize(doc_words)
        term = normalize([word])
        if term[0] in normalize_words:
            relevation_result = get_relevation(normalize_words, term[0])
            result.append({'id': doc['id'], 'count': relevation_result})
    sorted_result = get_sort(result)
    return sorted_result

def normalize(words: list) -> set:
    result = []
    for token in words:
        term = ''.join(re.findall(r'\w+', token)).lower()
        result.append(term)
    return result

def get_relevation(normalize_words: list, word: str) -> dict:
	count_inner = normalize_words.count(word)
	return count_inner

def get_sort(result):
	result.sort(key=lambda x: x['count'])
	result_count = [x['id'] for x in result]
	return result_count[::-1]