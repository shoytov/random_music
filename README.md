# Random Music

Случайный выбор релизов из коллекции Discogs + отображение обложки.

## Установка

### Требования

- Python >= 3.13, < 4.0
- Poetry

### Установка зависимостей

```bash
poetry install --no-interaction --no-ansi 
```

## Настройка окружения

Создайте файл `.env` в корневой директории проекта:

```bash
DISCOGS_TOKEN=your_discogs_token_here
DISCOGS_DEFAULT_FOLDER=1  # номер папки коллекции на Discogs
RELEASE_TYPE_PARAM=all     # all, cd или vinyl
USER_AGENT="Mozilla/5.0 (compatible; RandomMusic/1.0)"
ACCEPT_HEADER="application/json"
ACCEPT_LANGUAGE_HEADER="en-US,en;q=0.9"
ACCEPT_ENCODING_HEADER="gzip, deflate"
```

Получите token на https://www.discogs.com/ru/settings/developers

## Запуск программы

### Базовый запуск (использует кэш)

```bash
python src/main.py
```

Показывает случайный релиз из выбранной папки коллекции с обложкой.

### С опциями

```bash
# Запуск без кэша (обновит данные с Discogs)
python src/main.py --no-cache

# Выбор конкретного номера папки коллекции
python src/main.py -n 42 -t vinyl

# Выбор типа релиза: all, cd, vinyl
python src/main.py -n 1 -t cd
```

### Аргументы

| Аргумент | Описание | Значение по умолчанию |
|----------|----------|----------------------|
| `-n` | Номер папки коллекции на Discogs | из `DISCOGS_DEFAULT_FOLDER` |
| `-t` | Тип релиза для отбора | из `RELEASE_TYPE_PARAM` (all/cd/vinyl) |
| `--no-cache` | Пропустить кэш, обновить данные с API | используется кэш |

### Примеры

```bash
# Случайный винил из папки 1
python src/main.py -n 1 -t vinyl

# Случайный CD без кэша
python src/main.py -n 42 -t cd --no-cache

# Все релизы (любой формат)
python src/main.py -n 1 -t all
```

## Выходные данные

Программа выводит:

- Исполнитель(а)
- Название релиза
- Тип (CD/Vinyl)
- Обложка альбома

## Структура проекта

```
src/
├── main.py          # точка входа
├── enums.py         # enum типы (ReleaseTypeParams, ReleaseTypeDiscogs)
├── settings.py      # конфигурация из .env
├── services/
│   └── choice_service.py  # выбор случайного релиза
└── data_{N}.json    # кэш собранных релизов (автосоздаётся)
```

## Конфигурация

Переменные окружения:

| Переменная | Описание | Пример |
|------------|----------|--------|
| `DISCOGS_TOKEN` | Token API Discogs | `abc123...xyz` |
| `DISCOGS_DEFAULT_FOLDER` | Дефолтная папка коллекции | `1` |
| `RELEASE_TYPE_PARAM` | Тип релиза по умолчанию | `all`, `cd`, `vinyl` |
| `USER_AGENT` | User-Agent для запросов | `Mozilla/5.0 ...` |
| `ACCEPT_HEADER` | Accept заголовок | `application/json` |
| `ACCEPT_LANGUAGE_HEADER` | Accept-Language | `en-US,en;q=0.9` |
| `ACCEPT_ENCODING_HEADER` | Accept-Encoding | `gzip, deflate` |

## Ограничения

- Работает только с публичной коллекцией Discogs (через API)
- Требует авторизованного токен Discogs
- Кэш хранится в файлах `data_{N}.json` в папке проекта
