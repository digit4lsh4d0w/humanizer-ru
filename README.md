# humanizer-ru

Скилл для AI-агентов: редактура русского текста без канцелярита, кальк и шаблонных оборотов нейросети. Скилл сохраняет смысл, факты и голос автора. В комплекте офлайн-сканер с баллом чистоты 0-100 и факт-замком.

## Что внутри

- `SKILL.md`: основной промпт скилла, режимы работы и жёсткие запреты.
- `references/`: каталог паттернов, аудит, проверка чистовика и правила обвязки чата.
- `edit-log.md`: журнал правил из живого фидбека.
- `src/humanizer-metrics/`: движок метрик и CLI-сканер `humanizer-ru`.
- `src/humanizer-tests/`: dev-пакет с регресс-тестами и фикстурами.

## Требования

- Python 3.15
- uv

## Установка

```bash
uv sync
```

Скилл можно установить как обычную папку с `SKILL.md`: скопируйте корень репозитория в каталог скиллов вашего агента. Сканеру нужны зависимости из `pyproject.toml`, поэтому перед запуском выполните `uv sync`.

## Запуск сканера

```bash
uv run humanizer-ru текст.txt
cat текст.txt | uv run humanizer-ru -
uv run humanizer-ru текст.txt --json
uv run humanizer-ru текст.txt --before исходник.txt
uv run humanizer-ru текст.txt --genre academic
```

Жанры: `marketing` (по умолчанию), `academic`, `legal`, `fiction`, `news`.

Сканер печатает балл чистоты, жёсткие запреты, маркеры, ритм, морфологию и структуру. С флагом `--before` он дополнительно проверяет, не появились ли в результате новые факты.

## Локальные проверки

Тесты живут в отдельном dev-пакете `humanizer-tests` (`src/humanizer-tests/`). `uv sync` ставит его по умолчанию из `[dependency-groups] dev`.

Все проверки одной командой:

```bash
uv run humanizer-check
```

Отдельный модуль:

```bash
uv run python -m humanizer_tests.test_markers
uv run python -m humanizer_tests.test_score
uv run python -m humanizer_tests.test_scan
uv run python -m humanizer_tests.test_facts_numbers
```

Все проверки работают локально и офлайн. Они не ходят в сеть, не устанавливают зависимости и не меняют файлы репозитория. Тесты сканера пишут только во временные каталоги.

## Лицензия

MIT. Подробности в `LICENSE`.
