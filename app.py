import os

from flask import Flask

app = Flask(__name__)


@app.route("/health")
def health():
    """Проверка работоспособности приложения."""
    return "ok\n"


@app.route("/")
def index():
    """Главная страница приложения."""
    message = os.getenv("APP_MESSAGE", "Hello from CI!")
    return f"{message}\n"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
