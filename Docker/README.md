# Flask + PostgreSQL + Docker + GitHub Actions

Этот репозиторий содержит пример простого веб-приложения на Flask с использованием PostgreSQL, упакованного в Docker контейнеры с настройкой CI/CD через GitHub Actions.

## 🚀 Возможности

- Простое REST API на Flask
- Подключение к PostgreSQL
- Докеризация приложения
- Настройка CI/CD с GitHub Actions
- Автоматическое развертывание на Heroku
- Тестирование с использованием pytest

## 🛠 Установка и запуск

### Требования

- Docker и Docker Compose
- Python 3.9+
- Git

### Запуск с помощью Docker (рекомендуется)

1. Клонируйте репозиторий:
   ```bash
   git clone <ваш-репозиторий>
   cd <имя-репозитория>
   ```

2. Запустите приложение с помощью Docker Compose:
   ```bash
   docker-compose up --build
   ```

3. Приложение будет доступно по адресу: http://localhost:5000

### Локальная установка (без Docker)

1. Создайте и активируйте виртуальное окружение:
   ```bash
   python -m venv venv
   source venv/bin/activate  # На Windows: venv\Scripts\activate
   ```

2. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

3. Запустите приложение:
   ```bash
   python app.py
   ```

## 🧪 Тестирование

Для запуска тестов выполните:

```bash
pytest tests/
```

Или с покрытием кода:

```bash
pytest --cov=app tests/
```

## 🔄 CI/CD

В проекте настроен GitHub Actions workflow, который:
1. Запускает тесты при каждом пуше в ветку `main`
2. Публикует покрытие кода в Codecov
3. Автоматически деплоит приложение на Heroku при успешном прохождении тестов

### Настройка переменных окружения

Для работы CI/CD необходимо добавить следующие секреты в настройках вашего репозитория (Settings > Secrets > Actions):

- `HEROKU_API_KEY` - API ключ Heroku
- `HEROKU_APP_NAME` - Имя вашего приложения на Heroku
- `CODECOV_TOKEN` - Токен для загрузки отчета о покрытии кода (опционально)

## 🐳 Docker

- `Dockerfile` - конфигурация для сборки образа приложения
- `docker-compose.yml` - настройка сервисов приложения и базы данных

## 📝 Лицензия

Этот проект распространяется по лицензии MIT. См. файл [LICENSE](LICENSE) для дополнительной информации.

---

Разработано с ❤️ для Junior Python разработчиков
