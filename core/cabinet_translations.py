"""Runtime translations for the authenticated workspace interface."""

PHRASES = {
    # Shell and authentication
    'Особистий кабінет': ('Workspace', 'Arbeitsbereich'),
    'Кабінет': ('Workspace', 'Arbeitsbereich'),
    'Вхід —': ('Sign in —', 'Anmeldung —'),
    'Особистий': ('Personal', 'Persönlicher'),
    'кабінет.': ('workspace.', 'Arbeitsbereich.'),
    'Єдиний простір команди для завдань, прогресу та зворотного зв’язку.': (
        'One team space for tasks, progress and feedback.',
        'Ein gemeinsamer Bereich für Aufgaben, Fortschritt und Feedback.',
    ),
    'Неправильний логін або пароль.': ('Incorrect username or password.', 'Benutzername oder Passwort ist falsch.'),
    'Увійти до системи': ('Sign in', 'Anmelden'),
    '← На сайт': ('← Back to website', '← Zur Website'),
    'Робочий простір': ('Workspace', 'Arbeitsbereich'),
    'Завдання': ('Tasks', 'Aufgaben'),
    'Нове завдання': ('New task', 'Neue Aufgabe'),
    'Вхідні': ('Inbox', 'Posteingang'),
    'Автозавдання': ('Automated tasks', 'Automatische Aufgaben'),
    'Команда': ('Team', 'Team'),
    'Блог': ('Blog', 'Blog'),
    'Автоблог': ('Automated blog', 'Automatischer Blog'),
    'Налаштування сайту': ('Website settings', 'Website-Einstellungen'),
    'Мій профіль': ('My profile', 'Mein Profil'),
    'Мої завдання': ('My tasks', 'Meine Aufgaben'),
    'Вийти': ('Sign out', 'Abmelden'),
    'Меню': ('Menu', 'Menü'),
    'Адміністратор': ('Administrator', 'Administrator/in'),
    'Працівник': ('Employee', 'Mitarbeiter/in'),

    # Common actions and fields
    'Зберегти налаштування AI': ('Save AI settings', 'KI-Einstellungen speichern'),
    'Зберегти': ('Save', 'Speichern'),
    'Скасувати': ('Cancel', 'Abbrechen'),
    'Додати': ('Add', 'Hinzufügen'),
    'Змінити': ('Edit', 'Bearbeiten'),
    'Видалити': ('Delete', 'Löschen'),
    'Надіслати': ('Send', 'Senden'),
    'Застосувати': ('Apply', 'Anwenden'),
    'Скинути': ('Reset', 'Zurücksetzen'),
    'Логін': ('Username', 'Benutzername'),
    'Логин': ('Username', 'Benutzername'),
    'Пароль': ('Password', 'Passwort'),
    'Ім’я': ('First name', 'Vorname'),
    'Прізвище': ('Last name', 'Nachname'),
    'Посада': ('Position', 'Position'),
    'Фотографія': ('Photo', 'Foto'),
    'Новий пароль': ('New password', 'Neues Passwort'),
    'Залиште порожнім, щоб не змінювати пароль.': (
        'Leave blank to keep the current password.',
        'Leer lassen, um das aktuelle Passwort beizubehalten.',
    ),
    'Наразі:': ('Currently:', 'Aktuell:'),
    'Слаг:': ('Slug:', 'Slug:'),
    'Змінити:': ('Change:', 'Ändern:'),
    'Очистити': ('Clear', 'Entfernen'),

    # Photo picker
    'Видалити фото': ('Delete photo', 'Foto löschen'),
    'немає фото': ('no photo', 'kein Foto'),
    'Вибрати файл': ('Choose file', 'Datei auswählen'),
    'Файл не вибрано': ('No file selected', 'Keine Datei ausgewählt'),
    'фото': ('photo', 'Foto'),

    # Task list and filters
    'усього завдань': ('total tasks', 'Aufgaben gesamt'),
    'виконано': ('completed', 'erledigt'),
    'прострочено': ('overdue', 'überfällig'),
    'працівників': ('employees', 'Mitarbeitende'),
    'нових повідомлень': ('new messages', 'neue Nachrichten'),
    'Знайти завдання': ('Find a task', 'Aufgabe suchen'),
    'Статус': ('Status', 'Status'),
    'Усі статуси': ('All statuses', 'Alle Status'),
    'Активні': ('Active', 'Aktiv'),
    'Виконані': ('Completed', 'Erledigt'),
    'Прострочені': ('Overdue', 'Überfällig'),
    'Пріоритет': ('Priority', 'Priorität'),
    'Будь-який пріоритет': ('Any priority', 'Beliebige Priorität'),
    'Низький': ('Low', 'Niedrig'),
    'Середній': ('Medium', 'Mittel'),
    'Високий': ('High', 'Hoch'),
    'Терміновий': ('Urgent', 'Dringend'),
    'Усі працівники': ('All employees', 'Alle Mitarbeitenden'),
    'Обрати всі завдання': ('Select all tasks', 'Alle Aufgaben auswählen'),
    'Обрати всі активні': ('Select all active tasks', 'Alle aktiven Aufgaben auswählen'),
    'Обрати завдання': ('Select task', 'Aufgabe auswählen'),
    'активних': ('active', 'aktiv'),
    'обрано': ('selected', 'ausgewählt'),
    '✓ Виконано': ('✓ Complete', '✓ Erledigen'),
    '✓ Позначити виконаними': ('✓ Mark as completed', '✓ Als erledigt markieren'),
    'Видалити обрані завдання без можливості відновлення?': (
        'Delete the selected tasks permanently?',
        'Ausgewählte Aufgaben unwiderruflich löschen?',
    ),
    'Активних завдань за обраними фільтрами немає.': (
        'No active tasks match the selected filters.',
        'Keine aktiven Aufgaben entsprechen den ausgewählten Filtern.',
    ),
    'Виконані завдання': ('Completed tasks', 'Erledigte Aufgaben'),
    'виконавець': ('assignee', 'zuständige Person'),
    'виконавців': ('assignees', 'Zuständige'),
    'пунктів': ('items', 'Punkte'),
    'до ': ('due ', 'fällig '),

    # Task creation
    'AI-помічник': ('AI assistant', 'KI-Assistent'),
    'Опишіть завдання своїми словами — помічник підготує заголовок, опис, чекліст, пріоритет і дедлайн.': (
        'Describe the task in your own words and the assistant will prepare a title, description, checklist, priority and deadline.',
        'Beschreiben Sie die Aufgabe in eigenen Worten. Der Assistent erstellt Titel, Beschreibung, Checkliste, Priorität und Frist.',
    ),
    'Опис завдання для AI': ('Task description for AI', 'Aufgabenbeschreibung für die KI'),
    'Згенерувати завдання': ('Generate task', 'Aufgabe generieren'),
    'Заголовок': ('Title', 'Titel'),
    'Опис': ('Description', 'Beschreibung'),
    'Що потрібно зробити?': ('What needs to be done?', 'Was ist zu tun?'),
    'Деталі завдання…': ('Task details…', 'Aufgabendetails…'),
    'Дедлайн': ('Deadline', 'Frist'),
    'Чекліст (кожен пункт з нового рядка)': (
        'Checklist (one item per line)',
        'Checkliste (ein Punkt pro Zeile)',
    ),
    'Кому надіслати': ('Send to', 'Senden an'),
    'Усім працівникам': ('All employees', 'Alle Mitarbeitenden'),
    'Завдання з’явиться у всієї активної команди': (
        'The task will appear for the entire active team',
        'Die Aufgabe erscheint für das gesamte aktive Team',
    ),
    'Спочатку додайте працівників у розділі «Команда».': (
        'Add employees in the Team section first.',
        'Fügen Sie zuerst Mitarbeitende im Bereich „Team“ hinzu.',
    ),
    'Оберіть хоча б одного працівника.': (
        'Select at least one employee.',
        'Wählen Sie mindestens eine Person aus.',
    ),
    'Створити й розіслати': ('Create and assign', 'Erstellen und zuweisen'),
    'Надіслати завдання': ('Send task', 'Aufgabe senden'),
    'Надсилаємо…': ('Sending…', 'Wird gesendet…'),
    'Спочатку опишіть завдання.': ('Describe the task first.', 'Beschreiben Sie zuerst die Aufgabe.'),
    'Міркую…': ('Thinking…', 'Denke nach…'),
    'Помилка:': ('Error:', 'Fehler:'),
    'Готово в офлайн-режимі. Додайте ключ у налаштуваннях AI для повноцінної генерації.': (
        'Ready in offline mode. Add an API key in AI settings for full generation.',
        'Im Offline-Modus fertig. Hinterlegen Sie für die vollständige Generierung einen API-Schlüssel in den KI-Einstellungen.',
    ),
    'Готово в офлайн-режимі. Для реального пошуку новин налаштуйте Claude і вебпошук.': (
        'Ready in offline mode. Configure Claude and web search for live news.',
        'Im Offline-Modus fertig. Konfigurieren Sie Claude und die Websuche für aktuelle News.',
    ),
    'підготувати макет': ('prepare the layout', 'Layout vorbereiten'),
    'зверстати сторінку': ('build the page', 'Seite umsetzen'),
    'перевірити на телефоні': ('test on a phone', 'auf dem Smartphone testen'),

    # Task details and feedback
    'Загальний прогрес:': ('Overall progress:', 'Gesamtfortschritt:'),
    'від ': ('from ', 'von '),
    'Завдання виконано — адміністратор уже бачить результат.': (
        'Task completed — the administrator can already see the result.',
        'Aufgabe erledigt — die Administration sieht das Ergebnis bereits.',
    ),
    'Чекліста немає — повідомте адміністратору про виконання нижче.': (
        'There is no checklist. Tell the administrator about completion below.',
        'Es gibt keine Checkliste. Informieren Sie die Administration unten über die Erledigung.',
    ),
    'Зворотний зв’язок з адміністратором': ('Feedback with administrator', 'Austausch mit der Administration'),
    'Виникло запитання або проблема — напишіть, адміністратор отримає сповіщення.': (
        'Have a question or problem? Write a message and the administrator will be notified.',
        'Bei Fragen oder Problemen können Sie eine Nachricht senden. Die Administration wird benachrichtigt.',
    ),
    'Повідомлення адміністратору': ('Message to administrator', 'Nachricht an die Administration'),
    'Написати адміністратору…': ('Write to the administrator…', 'An die Administration schreiben…'),
    'Відповідь працівнику': ('Reply to employee', 'Antwort an Mitarbeitende'),
    'Відповісти ': ('Reply to ', 'Antwort an '),
    '✅ виконано': ('✅ completed', '✅ erledigt'),

    # Inbox
    'Вхідні від працівників': ('Employee inbox', 'Posteingang von Mitarbeitenden'),
    'щодо завдання': ('about task', 'zur Aufgabe'),
    'Повідомлень поки немає.': ('No messages yet.', 'Noch keine Nachrichten.'),

    # Team and profile
    'Працівник:': ('Employee:', 'Mitarbeiter/in:'),
    'Редагування працівника': ('Edit employee', 'Mitarbeiter/in bearbeiten'),
    '(не змінюється)': ('(cannot be changed)', '(kann nicht geändert werden)'),
    'Ім’я, посаду й логін може змінити адміністратор. Ви можете оновити лише фотографію.': (
        'Only an administrator can change your name, position and username. You can update only your photo.',
        'Name, Position und Benutzername können nur von der Administration geändert werden. Sie können nur Ihr Foto aktualisieren.',
    ),
    'Активних завдань:': ('Active tasks:', 'Aktive Aufgaben:'),
    'логін:': ('username:', 'Benutzername:'),
    '+ Новий працівник': ('+ New employee', '+ Neue Person'),
    'Працівників поки немає.': ('No employees yet.', 'Noch keine Mitarbeitenden.'),
    'Видалити працівника': ('Delete employee', 'Mitarbeiter/in löschen'),
    'Його завдання також буде видалено.': (
        'Their tasks will also be deleted.',
        'Die zugehörigen Aufgaben werden ebenfalls gelöscht.',
    ),

    # Blog
    '+ Нова стаття': ('+ New article', '+ Neuer Artikel'),
    'опубліковано': ('published', 'veröffentlicht'),
    'чернетка': ('draft', 'Entwurf'),
    'Видалити статтю': ('Delete article', 'Artikel löschen'),
    'Статей поки немає.': ('No articles yet.', 'Noch keine Artikel.'),
    'Створіть першу': ('Create the first one', 'Ersten Artikel erstellen'),
    'або згенеруйте новину в розділі «Автоблог».': (
        'or generate a news article in Automated blog.',
        'oder generieren Sie einen Beitrag im automatischen Blog.',
    ),
    'Редагування статті': ('Edit article', 'Artikel bearbeiten'),
    'Нова стаття': ('New article', 'Neuer Artikel'),
    'Стаття': ('Article', 'Artikel'),
    'Про цю статтю': ('About this article', 'Über diesen Artikel'),
    'створено помічником': ('created by assistant', 'vom Assistenten erstellt'),
    'Джерело:': ('Source:', 'Quelle:'),
    'посилання ↗': ('link ↗', 'Link ↗'),
    'Відкрити на сайті ↗': ('Open on website ↗', 'Auf der Website öffnen ↗'),
    'Анонс': ('Excerpt', 'Teaser'),
    'Текст статті': ('Article text', 'Artikeltext'),
    'Обкладинка': ('Cover image', 'Titelbild'),
    'обкладинка': ('cover image', 'Titelbild'),
    'Опублікувати': ('Publish', 'Veröffentlichen'),
    'Одразу з’явиться у блозі на сайті': (
        'It will immediately appear in the website blog',
        'Der Artikel erscheint sofort im Website-Blog',
    ),
    'Опишіть тему — помічник напише статтю. Або натисніть «Знайти новину», і він підбере свіжу IT-новину. З ключем Claude API працює реальний вебпошук, без нього — офлайн-шаблон.': (
        'Describe a topic and the assistant will write an article. Or click “Find news” to select a recent IT story. Claude API enables live web search; without it, an offline template is used.',
        'Beschreiben Sie ein Thema und der Assistent schreibt einen Artikel. Mit „News suchen“ wird eine aktuelle IT-Meldung ausgewählt. Mit Claude API funktioniert die Websuche, sonst wird eine Offline-Vorlage verwendet.',
    ),
    'Згенерувати за темою': ('Generate from topic', 'Aus Thema generieren'),
    'Знайти новину': ('Find news', 'News suchen'),
    'Спочатку опишіть тему статті.': ('Describe the article topic first.', 'Beschreiben Sie zuerst das Artikelthema.'),
    'Шукаю свіжу новину…': ('Looking for recent news…', 'Suche aktuelle News…'),
    'Пишу статтю…': ('Writing article…', 'Artikel wird geschrieben…'),
    'Наприклад: як ми обираємо стек для інтернет-магазину': (
        'For example: how we choose a stack for an online store',
        'Zum Beispiel: Wie wir den Stack für einen Onlineshop auswählen',
    ),
    'Про що стаття?': ('What is the article about?', 'Worum geht es im Artikel?'),
    'Короткий анонс для картки': ('Short card excerpt', 'Kurzer Teaser für die Karte'),

    # Website settings
    'Основне': ('General', 'Allgemein'),
    'Назва сайту': ('Website name', 'Website-Name'),
    'Слоган': ('Tagline', 'Slogan'),
    'Мова сайту за замовчуванням': ('Default website language', 'Standardsprache der Website'),
    'Застосовується для нових відвідувачів; кожен може самостійно перемкнути мову у шапці сайту.': (
        'Used for new visitors; everyone can change the language in the website header.',
        'Wird für neue Besucher verwendet; die Sprache kann jederzeit im Website-Header geändert werden.',
    ),
    'Логотип': ('Logo', 'Logo'),
    'Видалити логотип': ('Delete logo', 'Logo löschen'),
    'Обрати файл': ('Choose file', 'Datei auswählen'),
    'Новий файл не обрано': ('No new file selected', 'Keine neue Datei ausgewählt'),
    'Контакти': ('Contacts', 'Kontakte'),
    'Адреса': ('Address', 'Adresse'),
    'без @': ('without @', 'ohne @'),
    'номер': ('number', 'Nummer'),
    'Зміни одразу з’являться на всьому сайті: у шапці, футері й контактах.': (
        'Changes appear immediately across the website: header, footer and contacts.',
        'Änderungen erscheinen sofort auf der gesamten Website: im Header, Footer und Kontaktbereich.',
    ),
    '📞 Телефони на сайті': ('📞 Website phone numbers', '📞 Telefonnummern auf der Website'),
    'Телефонів поки немає — додайте перший.': (
        'No phone numbers yet — add the first one.',
        'Noch keine Telefonnummern — fügen Sie die erste hinzu.',
    ),
    '+ Додати телефон': ('+ Add phone number', '+ Telefonnummer hinzufügen'),
    'Видалити цей телефон із сайту?': (
        'Remove this phone number from the website?',
        'Diese Telefonnummer von der Website entfernen?',
    ),
    'підпис (відділ продажу…)': ('label (sales department…)', 'Bezeichnung (Vertrieb…)'),
    'Підпис телефону': ('Phone label', 'Telefonbezeichnung'),
    'Номер телефону': ('Phone number', 'Telefonnummer'),

    # AI settings
    '🤖 AI-помічники': ('🤖 AI assistants', '🤖 KI-Assistenten'),
    'Ключі та моделі для AI-помічників завдань і блогу. Без ключа помічники працюють в офлайн-режимі. Ключі зберігаються в БД і не відображаються у вихідному коді сторінки.': (
        'Keys and models for task and blog AI assistants. Without a key, assistants work offline. Keys are stored in the database and never exposed in page source.',
        'Schlüssel und Modelle für die KI-Assistenten von Aufgaben und Blog. Ohne Schlüssel arbeiten sie offline. Schlüssel werden in der Datenbank gespeichert und nicht im Seitenquelltext ausgegeben.',
    ),
    'офлайн: ключ не задано': ('offline: no key configured', 'offline: kein Schlüssel hinterlegt'),
    'ключ є, але SDK не встановлено': ('key configured, but SDK is not installed', 'Schlüssel vorhanden, SDK nicht installiert'),
    'готовий ·': ('ready ·', 'bereit ·'),
    'Активний режим: OFFLINE': ('Active mode: OFFLINE', 'Aktiver Modus: OFFLINE'),
    'Активний:': ('Active:', 'Aktiv:'),
    'Провайдер': ('Provider', 'Anbieter'),
    'Ключ Claude API': ('Claude API key', 'Claude API-Schlüssel'),
    'Ключ OpenAI API': ('OpenAI API key', 'OpenAI API-Schlüssel'),
    'Модель Claude': ('Claude model', 'Claude-Modell'),
    'Модель OpenAI': ('OpenAI model', 'OpenAI-Modell'),
    'Claude Opus 4.8 — розумніший': ('Claude Opus 4.8 — smartest', 'Claude Opus 4.8 — am intelligentesten'),
    'Claude Sonnet 4.6 — швидший і дешевший': ('Claude Sonnet 4.6 — faster and cheaper', 'Claude Sonnet 4.6 — schneller und günstiger'),
    'Claude Haiku 4.5 — найшвидший': ('Claude Haiku 4.5 — fastest', 'Claude Haiku 4.5 — am schnellsten'),
    'GPT-4o — універсальна': ('GPT-4o — versatile', 'GPT-4o — vielseitig'),
    'GPT-4o mini — швидка й економна': ('GPT-4o mini — fast and economical', 'GPT-4o mini — schnell und sparsam'),
    'GPT-4.1 — точніша для складних завдань': ('GPT-4.1 — more precise for complex tasks', 'GPT-4.1 — präziser für komplexe Aufgaben'),
    'GPT-4.1 mini — баланс швидкості та якості': ('GPT-4.1 mini — balance of speed and quality', 'GPT-4.1 mini — ausgewogenes Verhältnis von Tempo und Qualität'),
    'задано ✓ — порожньо = не змінювати': ('configured ✓ — blank = keep unchanged', 'hinterlegt ✓ — leer = unverändert'),
    'не задано': ('not configured', 'nicht hinterlegt'),
    'Видалити ключ Claude': ('Delete Claude key', 'Claude-Schlüssel löschen'),
    'Видалити ключ OpenAI': ('Delete OpenAI key', 'OpenAI-Schlüssel löschen'),
    'Навичка: вебпошук новин': ('Skill: web search for news', 'Funktion: Websuche für News'),
    'AI шукає свіжі новини в інтернеті для блогу (лише Claude)': (
        'AI searches the web for recent blog news (Claude only)',
        'Die KI sucht im Web nach aktuellen Blog-News (nur Claude)',
    ),
    'Додаткові інструкції для AI': ('Additional AI instructions', 'Zusätzliche KI-Anweisungen'),
    'Наприклад: пиши дружньо, згадуй наші послуги, уникай канцеляризмів': (
        'For example: write in a friendly tone, mention our services, avoid bureaucratic language',
        'Zum Beispiel: freundlich schreiben, unsere Leistungen erwähnen und Bürokratensprache vermeiden',
    ),
    'Додаткові інструкції додаються до системного промпту всіх помічників: тон, стиль і правила.': (
        'Additional instructions are added to every assistant’s system prompt: tone, style and rules.',
        'Zusätzliche Anweisungen werden zum System-Prompt aller Assistenten hinzugefügt: Ton, Stil und Regeln.',
    ),
    'Перевірка виконує один короткий реальний запит і може використати невелику кількість токенів.': (
        'The test makes one short real request and may use a small number of tokens.',
        'Der Test führt eine kurze echte Anfrage aus und kann eine geringe Anzahl Tokens verbrauchen.',
    ),
    'Перевірити Claude': ('Test Claude', 'Claude testen'),
    'Перевірити OpenAI': ('Test OpenAI', 'OpenAI testen'),

    # Automation
    'Автоматичний розподіл завдань': ('Automatic task assignment', 'Automatische Aufgabenverteilung'),
    'У вказаний час кожен працівник автоматично отримає завдання': (
        'At the specified time, every employee automatically receives tasks',
        'Zur festgelegten Zeit erhält jede Person automatisch Aufgaben',
    ),
    'Завдань кожному працівнику': ('Tasks per employee', 'Aufgaben pro Person'),
    'Скільки разів на тиждень': ('Times per week', 'Häufigkeit pro Woche'),
    'Час розподілу': ('Assignment time', 'Zeit der Verteilung'),
    'Стан': ('Status', 'Status'),
    'Увімкнено — розподіл': ('Enabled — assignment', 'Aktiviert — Verteilung'),
    'Вимкнено': ('Disabled', 'Deaktiviert'),
    'Останній розподіл:': ('Last assignment:', 'Letzte Verteilung:'),
    'Розподілів ще не було.': ('No assignments have run yet.', 'Noch keine Verteilung ausgeführt.'),
    '⚡ Розподілити завдання просто зараз': ('⚡ Assign tasks now', '⚡ Aufgaben jetzt verteilen'),
    'Завдання беруться з набору робочих шаблонів: перевірки сайтів, резервні копії, рев’ю коду, блог тощо. Кожне має чекліст і дедлайн та позначається значком': (
        'Tasks are selected from work templates such as website checks, backups, code reviews and blog work. Each includes a checklist and deadline and is marked with',
        'Aufgaben stammen aus Arbeitsvorlagen wie Website-Prüfungen, Backups, Code-Reviews und Blogarbeit. Jede enthält Checkliste und Frist und ist markiert mit',
    ),
    '1 раз': ('once', 'einmal'),
    '2 рази': ('twice', 'zweimal'),
    '3 рази': ('three times', 'dreimal'),
    'щодня': ('daily', 'täglich'),
    'раз на тиждень': ('time per week', 'Mal pro Woche'),
    'рази на тиждень': ('times per week', 'Mal pro Woche'),
    'Автопублікація новин': ('Automatic news publishing', 'Automatische News-Veröffentlichung'),
    'AI знаходить свіжу IT-новину й публікує статтю за розкладом': (
        'AI finds a recent IT story and publishes an article on schedule',
        'Die KI findet aktuelle IT-News und veröffentlicht planmäßig einen Artikel',
    ),
    'Публікувати раз на N днів': ('Publish every N days', 'Alle N Tage veröffentlichen'),
    'Час публікації': ('Publication time', 'Veröffentlichungszeit'),
    'Оновлювати дати статей': ('Refresh article dates', 'Artikeldaten aktualisieren'),
    'Раз на два дні наближає дати публікацій до поточної, щоб блог залишався актуальним': (
        'Every two days, moves publication dates closer to the present so the blog stays current',
        'Passt alle zwei Tage Veröffentlichungsdaten an, damit der Blog aktuell bleibt',
    ),
    'Автопостинг увімкнено — раз в': ('Automatic posting enabled — every', 'Automatische Veröffentlichung aktiv — alle'),
    'Автопостинг вимкнено': ('Automatic posting disabled', 'Automatische Veröffentlichung deaktiviert'),
    'Опубліковано статей:': ('Published articles:', 'Veröffentlichte Artikel:'),
    'з них AI:': ('AI-generated:', 'davon KI:'),
    'Останнє:': ('Latest:', 'Letzte Aktion:'),
    'Дій ще не було.': ('No actions yet.', 'Noch keine Aktionen.'),
    '📰 Опублікувати новину зараз': ('📰 Publish news now', '📰 News jetzt veröffentlichen'),
    '🔄 Оновити дати зараз': ('🔄 Refresh dates now', '🔄 Daten jetzt aktualisieren'),
    'Без ключа Claude API статті беруться з офлайн-шаблонів. Для реального вебпошуку новин задайте': (
        'Without a Claude API key, articles use offline templates. For live news web search, configure',
        'Ohne Claude API-Schlüssel werden Offline-Vorlagen verwendet. Für eine echte Websuche konfigurieren Sie',
    ),
    'і встановіть пакет': ('and install the package', 'und installieren Sie das Paket'),
    'AI-статті позначаються значком': ('AI articles are marked with', 'KI-Artikel sind markiert mit'),

    # Messages and validation
    'Спочатку оберіть завдання.': ('Select tasks first.', 'Wählen Sie zuerst Aufgaben aus.'),
    'Спочатку оберіть активні завдання.': ('Select active tasks first.', 'Wählen Sie zuerst aktive Aufgaben aus.'),
    'Невідома дія.': ('Unknown action.', 'Unbekannte Aktion.'),
    'Телефон додано.': ('Phone number added.', 'Telefonnummer hinzugefügt.'),
    'Телефон видалено.': ('Phone number deleted.', 'Telefonnummer gelöscht.'),
    'Налаштування AI збережено.': ('AI settings saved.', 'KI-Einstellungen gespeichert.'),
    'Налаштування сайту збережено.': ('Website settings saved.', 'Website-Einstellungen gespeichert.'),
    'Профіль оновлено.': ('Profile updated.', 'Profil aktualisiert.'),
    'Повідомлення надіслано адміністратору.': (
        'Message sent to the administrator.',
        'Nachricht an die Administration gesendet.',
    ),
    'Налаштування автоблогу збережено.': (
        'Automated blog settings saved.',
        'Einstellungen des automatischen Blogs gespeichert.',
    ),
    'Виконано завдань:': ('Tasks completed:', 'Erledigte Aufgaben:'),
    'Видалено завдань:': ('Tasks deleted:', 'Gelöschte Aufgaben:'),
    'Завдання надіслано:': ('Task sent to:', 'Aufgabe gesendet an:'),
    'Дані працівника': ('Employee details for', 'Mitarbeiterdaten für'),
    'Опубліковано статтю:': ('Article published:', 'Artikel veröffentlicht:'),
    'Оновлено дати': ('Dates updated for', 'Daten aktualisiert für'),
    'Автозавдання увімкнено ✅.': ('Automated tasks enabled ✅.', 'Automatische Aufgaben aktiviert ✅.'),
    'Автозавдання вимкнено.': ('Automated tasks disabled.', 'Automatische Aufgaben deaktiviert.'),
    'додано.': ('added.', 'hinzugefügt.'),
    'збережено.': ('saved.', 'gespeichert.'),
    'видалено.': ('deleted.', 'gelöscht.'),
    'оновлено.': ('updated.', 'aktualisiert.'),
    'статей.': ('articles.', 'Artikel.'),
    'Не вдалося створити статтю.': ('Could not create the article.', 'Artikel konnte nicht erstellt werden.'),
    'Опишіть завдання.': ('Describe the task.', 'Beschreiben Sie die Aufgabe.'),
    'працівникам.': ('employees.', 'Mitarbeitenden.'),
    'Оберіть працівників або позначте «Надіслати всім».': (
        'Select employees or choose “Send to all”.',
        'Wählen Sie Mitarbeitende oder „An alle senden“.',
    ),
    'Такий логін уже зайнятий.': ('This username is already taken.', 'Dieser Benutzername ist bereits vergeben.'),
    'Обов’язкове поле.': ('This field is required.', 'Dieses Feld ist erforderlich.'),
    'Введіть правильну адресу електронної пошти.': (
        'Enter a valid email address.',
        'Geben Sie eine gültige E-Mail-Adresse ein.',
    ),
}


def translate_cabinet_html(html, lang):
    if lang not in ('en', 'de'):
        return html
    import re

    protected = []

    def protect(match):
        protected.append(match.group(0))
        return f'__CABINET_PROTECTED_{len(protected) - 1}__'

    html = re.sub(r'(?i)(?<=\s)value=(["\']).*?\1', protect, html)
    html = re.sub(r'(?is)(<textarea\b[^>]*>).*?(</textarea>)', protect, html)
    index = 0 if lang == 'en' else 1
    for source in sorted(PHRASES, key=len, reverse=True):
        html = html.replace(source, PHRASES[source][index])
    for number, original in enumerate(protected):
        html = html.replace(f'__CABINET_PROTECTED_{number}__', original)
    return html
