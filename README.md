# NF IT два

Современный сайт IT-студии и внутренняя система управления задачами.

## Быстрый старт

```bash
git clone https://github.com/vonnabi/nf-it-dva.git
cd nf-it-dva
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed
python manage.py runserver
```

Сайт: http://127.0.0.1:8000  
Кабинет: http://127.0.0.1:8000/cabinet/

## Демо-доступы

| Роль | Логин | Пароль |
|---|---|---|
| Администратор | `admin` | `admin123` |
| Сотрудник | `ivan` | `ivan123` |
| Сотрудник | `olga` | `olga123` |
| Сотрудник | `max` | `max123` |

AI-помощник работает в локальном режиме без внешнего ключа. Для Claude API задайте
`ANTHROPIC_API_KEY`.
