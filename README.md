from search_engine.search_engine import search

# Текст документов
doc1 = "I can't shoot straight unless I've had a pint!"
doc2 = "Don't shoot shoot shoot that thing at me."
doc3 = "I'm your shooter."

# создание документа
# документ имеет два атрибута "id" и "text"
docs = [
    {'id': 'doc1', 'text': doc1},
    {'id': 'doc2', 'text': doc2},
    {'id': 'doc3', 'text': doc3},
]

# поисковый движок проводит поиск
result = search(docs, 'shoot')

print(result)  # => ['doc1', 'doc2']

# Документы пусты
search([], 'shoot') # []

# Поисковый движок

[![hexlet-check](https://github.com/NoFate35/algorithms-project-69/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/NoFate35/algorithms-project-69/actions)

Изучите структуры данных в поисковых системах, освойте ключевые методы поиска и метрики релевантности, а также постройте обратный индекс.

Учебный проект Хекслета: https://ru.hexlet.io/programs/algorithms


## Стек

- Java

## Установка

<!-- Опишите установку: клонирование, зависимости, переменные окружения -->

```bash
git clone https://github.com/NoFate35/algorithms-project-69.git
cd algorithms-project-69
```

## Использование

<!-- Добавьте примеры запуска и запись asciinema — именно это смотрит работодатель -->

---

<details>
<summary>Автоматические тесты Хекслета</summary>

Тесты запускаются на каждый коммит. За запуск отвечает файл `.github/workflows/hexlet-check.yml` — не удаляйте и не переименовывайте ни его, ни репозиторий.

</details>

## О Хекслете

[Хекслет](https://ru.hexlet.io/) — школа программирования: авторские программы обучения с практикой, поддержкой наставников и реальными проектами, которые остаются в резюме. Этот репозиторий — один из таких проектов.
