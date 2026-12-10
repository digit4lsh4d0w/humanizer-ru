# humanizer-ru

Скилл для AI-агентов: редактура русского текста без канцелярита, кальк и шаблонных оборотов нейросети. Скилл сохраняет смысл, факты и голос автора. В комплекте офлайн-сканер с баллом чистоты 0-100 и факт-замком.

## Что внутри

- `SKILL.md`: основной промпт скилла, режимы работы и жёсткие запреты.
- `references/`: каталог паттернов, аудит, проверка чистовика и правила обвязки чата.
- `edit-log.md`: журнал правил из живого фидбека.
- `scripts/scan.py`: детерминированный сканер текста.
- `src/humanizer_metrics/`: движок метрик, маркеров, ритма, морфологии и факт-замка.
- `scripts/`: локальные гейты и регресс-тесты.
- `tests/fixtures/`: два текста для стресс-тестов сканера.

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
uv run python scripts/scan.py текст.txt
cat текст.txt | uv run python scripts/scan.py -
uv run python scripts/scan.py текст.txt --json
uv run python scripts/scan.py текст.txt --before исходник.txt
uv run python scripts/scan.py текст.txt --genre academic
```

Жанры: `marketing` (по умолчанию), `academic`, `legal`, `fiction`, `news`.

Сканер печатает балл чистоты, жёсткие запреты, маркеры, ритм, морфологию и структуру. С флагом `--before` он дополнительно проверяет, не появились ли в результате новые факты.

## Локальные проверки

```bash
uv run python scripts/test_markers.py
uv run python scripts/test_score.py
uv run python scripts/test_scan.py
uv run python scripts/test_facts_numbers.py
uv run python scripts/test_scan_gate.py
uv run python scripts/lint_skill.py
uv run python scripts/check_examples.py
uv run python scripts/self_scan.py
uv run python scripts/test_gates.py
```

Все проверки работают локально и офлайн. Они не ходят в сеть, не устанавливают зависимости и не меняют файлы репозитория. Тесты сканера пишут только во временные каталоги.

`scripts/scan_gate.py` проверяет балл по маске файлов и подходит для локального pre-commit:

```bash
uv run python scripts/scan_gate.py --files "**/*.md" --min-score 60
```

## Лицензия

MIT. Подробности в `LICENSE`.
