# RedX — Qwen training factory

Проект сборки RedX (Редекс), ИИ проекта Barabulka.

## Цель
Одна основная мультимодальная модель Qwen3-VL-2B-Instruct, адаптированная под характер RedX. Базовые веса скачиваются во время обучения; большие веса не хранятся в Git.

## Бесплатная архитектура
- GitHub Actions: бесплатные CPU-проверки датасета и конфигурации.
- Kaggle Notebooks: GPU fine-tuning при наличии бесплатной квоты. Доступность GPU и лимиты определяет Kaggle.
- Hugging Face: публикация готовых весов/артефактов, если потребуется.
- На телефоне: GGUF через совместимый runtime.

GitHub-hosted Actions не даёт бесплатную GPU для полноценного обучения 2B-модели. Поэтому этот workflow не притворяется, что обучает модель на CPU. Kaggle GPU запуск пока отдельный этап и потребует ручного старта ноутбука.

## Датасет
Положи JSONL в `data/redx_dataset.jsonl`. Каждая строка:
```json
{"instruction":"вопрос","output":"ответ RedX"}
```
В репозитории есть небольшой seed. Перед обучением добавь полный проверенный датасет.

## Проверка
GitHub → Actions → Validate RedX dataset → Run workflow.

## Важно о мультимодальности
Этот seed содержит текстовые примеры личности, а не обучающие изображения. Для настоящего vision fine-tuning нужны примеры с изображениями и совместимый multimodal trainer. Qwen3-VL GGUF обычно требует отдельный vision projector (mmproj) для image input в llama.cpp-подобном runtime. Один физический GGUF для полноценного зрения не гарантируется.

## Структура
- `configs/model.json` — параметры проекта.
- `data/redx_seed.jsonl` — маленький стартовый датасет.
- `scripts/validate_dataset.py` — валидатор.
- `.github/workflows/validate.yml` — бесплатная CPU-проверка.
