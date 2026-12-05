import sys

from search_engine.search_engine import search


def main() -> None:
    if len(sys.argv) < 2:
        print("Error: You must provide docs or word for search.")
        return

    docs = sys.args[0]
    word_for_search = sys.argv[1]


    print(engine(docs, word_for_search))


if __name__ == "__main__":
    main()