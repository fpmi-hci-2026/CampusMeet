# База знаний проекта CampusMeet (GitHub Wiki)

## Лабораторная №8: приложения и интеграция (2026–2027)

- [Академический отчет ЛР8](../docs/reports/Lab8_report.md) и [портал ЛР8](../docs/pages/lab8.html).
- Серверное приложение, JWT-сессии и MCP: [CampusMeet-Server](https://github.com/fpmi-hci-2026/CampusMeet-Server).
- Веб-приложение (Next.js): [CampusMeet-Web](https://github.com/fpmi-hci-2026/CampusMeet-Web); мобильное (Expo): [CampusMeet-Mobile](https://github.com/fpmi-hci-2026/CampusMeet-Mobile).
- Проектирование промптов и правила проверки кода от ИИ: [AI_Engineering_Prompts.md](AI_Engineering_Prompts.md#4-лабораторная-8-проектирование-промптов-для-разработки-приложений).

## Лабораторная №4: API и интеграции (2026–2027)

- [Академический отчет](../docs/reports/Lab4_report.md) и [портал ЛР4](../docs/pages/lab4.html).
- [Акторы → User Stories → Use Cases → API](API_Requirements_and_Use_Cases.md).
- [Логическая и физическая БД, 17 отношений](Database_Models_Lab4.md).
- [OpenAPI 3.0.3 и Swagger UI](../docs/api/index.html), [матрица маршрутов](../docs/api/route-matrix.md).
- [MCP Tools, Resources и Prompts](MCP_Server.md).
- [Инфраструктура и CI/CD](Infrastructure_and_CI.md).

Схема на десять таблиц и старые маршруты ниже сохранены как история ЛР1–3; актуальные уточнения находятся по ссылкам выше.

Добро пожаловать в официальную проектную вики-базу знаний экосистемы **CampusMeet / EventHub** — платформы для организации независимых локальных митапов, студенческих хакатонов и высокоскоростного офлайн-контроля QR-билетов.

Проект разрабатывается студентами 4 курса специальности «Программная инженерия» ФПМИ БГУ в рамках дисциплины **«Проектирование человеко-машинных интерфейсов» (ПЧМИ)**.

---

## Карта разделов Wiki

| Раздел Wiki | Описание содержания | Ссылка |
|:---|:---|:---:|
| **1. Главная страница** | Паспорт проекта, цели, аннотация и быстрые ссылки | [Home.md](Home.md) |
| **2. Функциональные требования** | Use Case диаграммы, перечень функциональных требований и текстовые сценарии взаимодействия | [Functional_Requirements.md](Functional_Requirements.md) |
| **3. Архитектура и структура файлов** | Архитектура экосистемы (Web + Mobile + API), дерево каталогов репозиториев | [Application_Architecture.md](Application_Architecture.md) |
| **4. Дополнительная спецификация** | Нефункциональные требования, безопасность (HMAC-SHA256), отказоустойчивость, эргономика | [Additional_Specification.md](Additional_Specification.md) |
| **5. Схема базы данных** | Реляционная модель данных (ER-диаграмма Mermaid), описание сущностей и DDL-скрипт | [Database_Schema.md](Database_Schema.md) |
| **6. Спецификация REST API** | Описание эндпоинтов, форматы запросов/ответов, интеграция с OSM Nominatim и Nager.Date | [API_Specification.md](API_Specification.md) |
| **7. Презентация проекта** | Концепция питча, структура слайдов, распределение ролей в команде и регламент Git-flow | [Project_Presentation.md](Project_Presentation.md) |
| **8. Требования в виде User Stories** | 12 User Stories, BDD-критерии (Given-When-Then), различия Web vs Mobile, матрица приоритетов | [User_Stories_and_BDD.md](User_Stories_and_BDD.md) |
| **9. Спецификация UML (PlantUML & Mermaid)** | Комплекс из 29 диаграмм (Use Case, Activity, Classes, Sequence, Component, Package, Deployment, ERD) | [UML_Specification.md](UML_Specification.md) |
| **10. AI-промпты системного аналитика** | Промпты для ИИ по методике SARD, демонстрация навыков аналитика и расширение историй | [AI_Engineering_Prompts.md](AI_Engineering_Prompts.md) |
| **11. Моделирование EventStorming** | Нотация Альберто Брандолини на 3 уровнях: Big Picture, Process Modeling, Software Design | [EventStorming.md](EventStorming.md) |
| **12. Моделирование Event Modeling** | Срезы Адама Димитрука (Command, View, Automation, Translation Patterns) | [Event_Modeling.md](Event_Modeling.md) |
| **13. Архитектура C4 Model** | Моделирование по Саймону Брауну: C1 Context, C2 Container, C3 Component, C4 Code | [C4_Architecture.md](C4_Architecture.md) |
| **14. Спецификация требований SRS** | Полное нормативное ТЗ по стандарту IEEE 830 / Карлу Вигерсу и матрица трассируемости | [Software_Requirements_Specification_SRS.md](Software_Requirements_Specification_SRS.md) |
| **15. Академический отчет по Лаб. №3** | Итоговый комплексный отчет по Лабораторной работе №3 | [docs/reports/Lab3_report.md](../docs/reports/Lab3_report.md) |


---

## Миссия и ключевая ценность продукта

Традиционная организация университетских и локальных IT-мероприятий сопряжена с постоянным организационным стрессом:
1. Регистрации через Google Forms приводят к **овербукингу** (в зале на 80 мест регистрируется 150 человек, а приходят 40 либо 100 и людям негде сесть).
2. На стойке регистрации волонтеры вручную ищут фамилии в бумажных распечатках или Excel, создавая **очереди у входа** со временем ожидания до 15–20 минут.
3. В цокольных этажах и лекционных аудиториях часто **отсутствует стабильный мобильный интернет и Wi-Fi**, из-за чего участники не могут открыть подтверждающее письмо с билетом.
4. Экстренные изменения в программе (смена аудитории, перенос доклада) тонут в общих чатах Telegram.

**CampusMeet ликвидирует эти проблемы благодаря:**
* **Offline-First архитектуре:** Персональный криптографический QR-билет кешируется в защищенной памяти смартфона и открывается за 1 секунду без интернета.
* **Высокоскоростному сканеру волонтера:** Мобильная камера валидирует билет менее чем за 500 мс с тактильной вибро-индикацией и звуковым сигналом.
* **Динамическому управлению квотами и листу ожидания (Waitlist):** Защита от переполнения залов и автоматическое перераспределение освободившихся мест.
* **Приоритетным Push-напоминаниям:** Оповещение за 15 минут до доклада и экстренные рассылки организатора в 1 тап при любых сдвигах тайминга.

---

## Ролевая модель экосистемы

1. **Слушатель (Attendee):** Поиск событий, регистрация в 1 клик, сохранение билета в смартфон / Apple Wallet, просмотр тайминга «Моя программа».
2. **Участник хакатона (Hacker / Team Lead):** Регистрация команды, умный поиск недостающих специалистов (Frontend, ML, Design) по навыкам, синхронные командные уведомления перед питчем.
3. **Волонтер-контролер (Volunteer):** Высокоскоростной оптический чекин гостей на стойке входа, оперативная проверка статуса и категории билета.
4. **Спикер (Speaker):** Подача заявок на доклады (Call for Papers), согласование тайминга и прикрепление презентаций.
5. **Организатор мероприятия (Organizer):** Полный контроль жизненного цикла в Web-кабинете — квоты, расписание, аналитика явки, экстренные сообщения.
6. **Администратор площадки / Куратор (University Patron):** Согласование дат и аудиторий, выгрузка сводных отчетов по вовлеченности студентов.

---

## Связанные репозитории и документация (Структура 4 репозиториев для подгрупп 12а и 12б)

* **[Комплексный отчет по Лабораторной работе №1](../docs/reports/Lab1_report.md)**
* **[Комплексный отчет по Лабораторной работе №2 (Информационная архитектура, CJM 7 персонажей, 7 раскадровок)](../docs/reports/Lab2_report.md)**
* **[Векторные UI макеты (6 SVG)](../docs/assets/mockups/) и [Вайрфреймы (6 SVG)](../docs/assets/wireframes/)**
* **[Анализ результатов исследования аудитории N=68](../docs/survey/survey_analysis.md)**
* **[Интерактивный сайт документации GitHub Pages](../docs/index.html)**
* **[Основной репозиторий CampusMeet (GitHub)](https://github.com/fpmi-hci-2026/CampusMeet)** (`git@github.com:fpmi-hci-2026/CampusMeet.git`)
* **[Репозиторий CampusMeet-Server (Серверное приложение и API)](https://github.com/fpmi-hci-2026/CampusMeet-Server)** (`git@github.com:fpmi-hci-2026/CampusMeet-Server.git`)
* **[Репозиторий CampusMeet-Web (Веб-клиент организатора)](https://github.com/fpmi-hci-2026/CampusMeet-Web)** (`git@github.com:fpmi-hci-2026/CampusMeet-Web.git`)
* **[Репозиторий CampusMeet-Mobile (Мобильный клиент)](https://github.com/fpmi-hci-2026/CampusMeet-Mobile)** (`git@github.com:fpmi-hci-2026/CampusMeet-Mobile.git`)
* **[DDL-скрипт базы данных SQL (CampusMeet-Server)](https://github.com/fpmi-hci-2026/CampusMeet-Server/blob/main/database/schema.sql)**
