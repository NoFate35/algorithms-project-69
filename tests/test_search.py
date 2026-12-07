import pytest

from search_engine.search_engine import search

@pytest.fixture
def doc1():
    doc1 = "I can't shoot straight unless I've had a pint!"
    return doc1

@pytest.fixture
def doc2():
    doc2 = "Don't shoot shoot shoot that thing at me."
    return doc2

@pytest.fixture
def doc3():
    doc3 = "I'm your shooter."
    return doc3

@pytest.fixture
def docs(doc1, doc2, doc3):
    docs = [
        {'id': 'doc1', 'text': doc1},
        {'id': 'doc2', 'text': doc2},
        {'id': 'doc3', 'text': doc3},
    ]
    return docs
"""
def test_search(docs):
    assert search(docs, 'shoot') == ['doc1', 'doc2']
    """

def test_searc_re(doc1):
    docs = [{'id': 'doc1', 'text': doc1}]
    assert search(docs, 'pint') == ['doc1']
    assert search(docs, 'pint!') == ['doc1']
    assert search(docs, "can't") == ['doc1']
    assert search(docs, 'can') == []

def test_relevation(docs):
    assert search(docs, 'shoot') == ['doc2', 'doc1']

def test_unclear_search(docs):
	result = search(docs, 'shoot at me')
    assert result == ['doc2', 'doc1']