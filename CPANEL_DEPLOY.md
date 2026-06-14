# Розгортання NF IT у cPanel

Цей пакет підготовлено для домену:

`precise-orange-panther.31-22-7-249.cpanel.site`

## 1. Завантаження

1. У File Manager відкрийте каталог домену.
2. Завантажте архів `nf-it-cpanel.zip`.
3. Видаліть стандартні файли PHP, якщо вони не потрібні.
4. Розпакуйте архів без додаткової вкладеної папки.

Після розпакування поруч мають лежати `manage.py`, `passenger_wsgi.py`,
`requirements.txt`, каталоги `config`, `templates`, `static` та `media`.

## 2. Python Application

У cPanel відкрийте **Setup Python App** або **Application Manager**:

- Python: `3.11` або новіший;
- Application root: каталог домену;
- Application URL: `precise-orange-panther.31-22-7-249.cpanel.site`;
- Startup file: `passenger_wsgi.py`;
- Entry point: `application`.

Створіть застосунок і відкрийте показану cPanel команду активації virtualenv.

## 3. Environment variables

Додайте в налаштування застосунку:

```text
DJANGO_DEBUG=0
DJANGO_SECRET_KEY=<довгий випадковий секрет>
DJANGO_ALLOWED_HOSTS=precise-orange-panther.31-22-7-249.cpanel.site
DJANGO_CSRF_TRUSTED_ORIGINS=https://precise-orange-panther.31-22-7-249.cpanel.site
DJANGO_SERVE_MEDIA=1
DJANGO_SECURE_SSL_REDIRECT=1
DJANGO_SECURE_HSTS_SECONDS=3600
```

Секрет можна створити командою:

```bash
python -c "import secrets; print(secrets.token_urlsafe(64))"
```

## 4. Підготовка застосунку

У cPanel Terminal перейдіть до каталогу проєкту, активуйте virtualenv і виконайте:

```bash
bash deploy_cpanel.sh
```

Після цього натисніть **Restart** у Setup Python App.

Відразу встановіть новий пароль адміністратора замість демонстраційного:

```bash
python manage.py changepassword admin
```

Також змініть або вимкніть демонстраційні облікові записи працівників у розділі
**Команда**. Не відкривайте сайт для відвідувачів із паролем `admin123`.

## 5. Cron для автоматизації

Автозавдання й автоблог не повинні працювати у фоновому потоці Passenger.
Додайте дві команди в **Cron Jobs** з періодом раз на 5 хвилин. Використовуйте
повні шляхи, які cPanel показує для virtualenv і каталогу застосунку:

```text
*/5 * * * * /home/USER/virtualenv/APP/3.11/bin/python /home/USER/APP/manage.py autotasks
*/5 * * * * /home/USER/virtualenv/APP/3.11/bin/python /home/USER/APP/manage.py autoblog
```

Команды лише перевіряють налаштований у кабінеті розклад. Для разового
примусового запуску автозавдань використовуйте `python manage.py autotasks --force`.

## 6. Перевірка

```bash
DJANGO_DEBUG=0 \
DJANGO_SECRET_KEY='ваш-секрет' \
DJANGO_ALLOWED_HOSTS='precise-orange-panther.31-22-7-249.cpanel.site' \
DJANGO_CSRF_TRUSTED_ORIGINS='https://precise-orange-panther.31-22-7-249.cpanel.site' \
python manage.py check --deploy
```

База `db.sqlite3` і каталог `media` входять до пакета, тому поточні користувачі,
статті, завдання та зображення переїдуть разом із сайтом. Перед наступними
оновленнями робіть резервну копію цих двох елементів.

З міркувань безпеки в готовому ZIP паролі усіх локальних користувачів вимкнені,
а збережені API-ключі очищені. Команда `changepassword admin` після розпакування
є обов'язковою.
