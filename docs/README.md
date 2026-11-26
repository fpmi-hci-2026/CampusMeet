# Документация и отчеты по проекту CampusMeet / EventHub

## Дисциплина: «Проектирование человеко-машинных интерфейсов» (ПЧМИ)
### Белорусский государственный университет, ФПМИ, Кафедра технологий программирования
**Учебный год:** 2026–2027

### Участники команды:
* Минчук Станислав
* Иванова Виктория
* Шварцман Дидар

---

## Реестр лабораторных работ семестрового цикла

В данном каталоге публикуются официальные академические отчеты, аналитические материалы и ссылки на интерактивные ресурсы по сквозному циклу из 8 лабораторных работ:

| № Лаб. | Тема лабораторной работы | Статус | Основные артефакты и отчеты |
|:---:|:---|:---:|:---|
| **Лаб. №1** | **Исследование пользователей и предметной области** | **ВЫПОЛНЕНО** | **[Комплексный отчет Lab1_report.md](./reports/Lab1_report.md)**<br/>**[Анализ опроса N=68 survey_analysis.md](./survey/survey_analysis.md)**<br/>**[Интерактивный портал GitHub Pages (index.html)](./index.html)** |
| **Лаб. №2** | **Проектирование информационной архитектуры и взаимодействия с пользователем** | **ВЫПОЛНЕНО** | **[Комплексный отчет Lab2_report.md](./reports/Lab2_report.md)**<br/>**[Вайрфреймы и дизайн-макеты](./assets/mockups/)**<br/>**[Интерактивный портал (index.html)](./index.html)** |
| **Лаб. №3** | **Разработка требований к программной системе** | **ВЫПОЛНЕНО** | **[Комплексный отчет Lab3_report.md](./reports/Lab3_report.md)**<br/>**[Диаграммы PlantUML & Mermaid (29 схем)](./diagrams/puml/)**<br/>**[Интерактивный портал (index.html)](./index.html)** |
| **Лаб. №4** | **Стили интеграции программных систем и проектирование API** | **ВЫПОЛНЕНО** | [Отчет Lab4](./reports/Lab4_report.md), [портал](./pages/lab4.html), [OpenAPI](./api/index.html), [6 диаграмм](./diagrams/lab4/); HTTP mock и MCP в Server |
| **Лаб. №5** | **Проектирование прототипа приложения** | **ВЫПОЛНЕНО** | [Отчет Lab5](./reports/Lab5_report.md), [Figma проект](https://www.figma.com/design/2OnyJ5J50I6kueehY3VDXa), [портал](./pages/lab5.html), [22 векторных ассета](./assets/lab5/); семантический дифференциал N=10, 6 сеток, 5 устройств, кликабельный прототип, Style Guide |
| **Лаб. №6** | **Тестирование и оценка качества прототипа приложения** | **ВЫПОЛНЕНО** | [Отчет Lab6](./reports/Lab6_report.md), [портал](./pages/lab6.html), [4 векторных ассета](./assets/lab6/); эмпирические тесты N=10, 12 моделей GOMS (Web), 3 модели TLM (Mobile), Treejack IA (95% успех), чек-листы, SUS (85.8 баллов, Grade A+), SUM (90.7%) |
| **Лаб. №7** | **Разработка API и серверной части приложения** | **ВЫПОЛНЕНО** | [Отчет Lab7](./reports/Lab7_report.md), [портал](./pages/lab7.html), [5 SVG-диаграмм](./diagrams/lab7/); FastAPI + Pydantic v2, HMAC-SHA256 билеты, Waitlist, Web-каталог и Mobile Pass, 53 теста (coverage 83%), Docker и GitHub Actions CI |
| **Лаб. №8** | **Серверное, веб- и мобильное приложения и их интеграция** | **ВЫПОЛНЕНО** | [Отчет Lab8](./reports/Lab8_report.md), [портал](./pages/lab8.html), [скриншоты и QA](./assets/lab8/); JWT-сессии, MCP на общей БД + Inspector, Next.js (Lighthouse 97–100, W3C 0 ошибок), Expo с офлайн-режимом, Semgrep CI |
| **Лаб. №8** | Оптический сканер билетов, полевое тестирование и комплексная защита проекта | *Запланировано* | Модуль камеры-сканера (<500 мс), нагрузочное тестирование, защита проекта |

---

## Структура файлов директории `/docs`

```text
docs/
├── README.md                    # Настоящий навигационный реестр отчетов
├── DESIGN_SYSTEM.md             # Спецификация монохромной дизайн-системы
├── index.html                   # Интерактивный портал документации GitHub Pages
├── pages/                       # Модульные страницы разделов курса
│   ├── lab1.html                # Лабораторная работа №1 (HCD, опрос N=68, 7 персон, As-Is)
│   ├── lab2.html                # Лабораторная работа №2 (ИА, CJM, вайрфреймы, 12 макетов)
│   ├── lab3.html                # Лабораторная работа №3 (29 схем UML, C4, SRS)
│   ├── lab4.html                # Лабораторная работа №4 (OpenAPI, Mock, MCP)
│   ├── lab5.html                # Лабораторная работа №5 (Прототип, дифференциал, сетки, Style Guide)
│   ├── lab6.html                # Лабораторная работа №6 (Тестирование, GOMS, TLM, Treejack, SUS, SUM)
│   ├── lab7.html                # Лабораторная работа №7 (FastAPI, HMAC-билеты, тесты, Docker & CI)
│   ├── lab8.html                # Лабораторная работа №8 (бекенд, Web, Mobile, MCP, CI)
│   └── wiki.html                # База знаний, DDL БД, API, HMAC токен, презентация
├── css/style.css                # Модульная дизайн-система портала
├── js/                          # Модульная клиентская архитектура JS (модули, данные, события)
├── reports/                     # Академические отчеты по лабораторным работам
│   ├── Lab1_report.md           # Итоговый отчет по Лабораторной работе №1 (16 разделов)
│   ├── Lab2_report.md           # Комплексный отчет по Лабораторной работе №2 (1466 строк, ИА, CJM 7 персонажей, 7 раскадровок)
│   └── Lab3_report.md           # Комплексный отчет по Лабораторной работе №3 (User Stories, BDD, UML, C4, SRS)
├── diagrams/puml/               # Реестр 29 векторных диаграмм PlantUML & SVG
├── survey/                      # Первичные данные и аналитика исследования пользователей (N=68)
│   ├── CampusMeet-Ответы_на_форму.csv  # Исходный CSV-датасет Google Forms
│   ├── survey_analysis.md       # Детальный аналитический отчет по социологическому опросу
│   └── survey_analysis_data.json # Агрегированные метрики и распределения в формате JSON
└── assets/                      # Графические материалы и иллюстрации
    ├── personas/                # Фотографии и аватары всех 7 синтезированных персонажей
    │   ├── artem.jpg, daria.jpg, maxim.jpg, kirill.jpg, viktor.jpg, sergey.jpg, vlad.jpg
    ├── wireframes/              # 6 векторных структурных схем низкой точности (Wireframes SVG)
    │   ├── wireframe_desktop_search_modal.svg (Omnibox ⌘K), wireframe_desktop_catalog.svg
    │   ├── wireframe_desktop_event_details.svg, wireframe_desktop_dashboard.svg
    │   ├── wireframe_mobile_ticket.svg, wireframe_mobile_scanner.svg
    └── mockups/                 # 6 цветных дизайн-макетов высокого уровня детализации (UI Mockups SVG)
        ├── mockup_desktop_catalog.svg, mockup_desktop_event_details.svg, mockup_desktop_dashboard.svg
        ├── mockup_mobile_catalog.svg, mockup_mobile_ticket.svg, mockup_mobile_scanner.svg
```

---

## Интерактивный просмотр отчетов

* **Локальный запуск GitHub Pages:**
  Откройте файл `docs/index.html` в любом современном веб-браузере (Google Chrome, Mozilla Firefox, Safari, Microsoft Edge). Портал поддерживает интерактивное переключение вкладок, визуализацию диаграмм Mermaid, темный режим и галерею персонажей с фотопортретами.
* **База знаний GitHub Wiki:**
  Полная вики-документация синхронизирована в каталоге `../wiki/` ([wiki/Home.md](../wiki/Home.md)).
* **База данных SQL:**
  Исполняемый DDL-скрипт с 10 таблицами и демонстрационными данными расположен в репозитории серверного приложения: [CampusMeet-Server / database/schema.sql](https://github.com/fpmi-hci-2026/CampusMeet-Server/blob/main/database/schema.sql).

## Лабораторная №4 — навигация

- [Модель требований и реестр Use Cases](../wiki/API_Requirements_and_Use_Cases.md).
- [Логическая и физическая БД](../wiki/Database_Models_Lab4.md).
- [MCP MVP](../wiki/MCP_Server.md).
- [Инфраструктура, CI и ограничения проверок](../wiki/Infrastructure_and_CI.md).
- Код расположен в Server, Web и Mobile; копия контракта в docs/api синхронизируется `python3 scripts/sync-lab4.py` из соседнего Server.
