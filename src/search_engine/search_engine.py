import re


def search(docs:list, token:str) -> list[str]:
    result = []
    for doc in docs:
        doc_words = doc['text'].split()
        normalize_words = normalize(doc_words)
        token_words = token.split()
        term = normalize(token_words)
        relevation_result = get_relevation(normalize_words, term)
        if relevation_result:
            result.append({'id': doc['id'], 'relevation': relevation_result})
    sorted_result = get_sort(result)
    return sorted_result

def normalize(words: list) -> set:
    result = []
    #print('words', words)
    for token in words:
        term = ''.join(re.findall(r'\w+', token)).lower()
        result.append(term)
    #print('result', result)
    return result

def get_relevation(words: list, terms: str) -> dict:
    count_inner = dict()
    for term in terms:
        count = words.count(term)
	    #print('words', words, 'terms', term)
        if count > 0:
            count_inner[term] = count
    return count_inner
	

def get_sort(result):
	result.sort(key=lambda x: len(x['relevation']))
	result.sort(key= lambda i: sum(i['relevation'].values()))
	result_count = [x['id'] for x in result]
	return result_count[::-1]