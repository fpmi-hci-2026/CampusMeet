# БЕЛОРУССКИЙ ГОСУДАРСТВЕННЫЙ УНИВЕРСИТЕТ
## Факультет прикладной математики и информатики
### Кафедра технологий программирования

---

# ОТЧЕТ ПО ЛАБОРАТОРНОЙ РАБОТЕ №8
### По курсу: «Проектирование человеко-машинных интерфейсов» (ПЧМИ)
## Тема: «Разработка серверного, веб- и мобильного приложений CampusMeet / EventHub и их интеграция»

**Команда проекта:** Минчук Станислав, Иванова Виктория, Шварцман Дидар  
**Преподаватель:** Давидовская М.И., старший преподаватель кафедры технологий программирования  
**Учебный год:** 2026–2027  
**Минск, 2026 г.**

---

## ОГЛАВЛЕНИЕ

1. [Введение и соответствие заданию](#1-введение-и-соответствие-заданию)
2. [Распределение работ и вклад участников](#2-распределение-работ-и-вклад-участников)
3. [Серверное приложение: завершение бекенда](#3-серверное-приложение-завершение-бекенда)
4. [Документация и проверка API](#4-документация-и-проверка-api)
5. [MCP-сервер и ИИ-ассистент](#5-mcp-сервер-и-ии-ассистент)
6. [Веб-приложение: адаптивная вёрстка](#6-веб-приложение-адаптивная-вёрстка)
7. [Мобильное приложение](#7-мобильное-приложение)
8. [Архитектура клиентской части и логика взаимодействия с API](#8-архитектура-клиентской-части-и-логика-взаимодействия-с-api)
9. [Доступность и качество](#9-доступность-и-качество)
10. [Скриншоты на разных устройствах и в разных браузерах](#10-скриншоты-на-разных-устройствах-и-в-разных-браузерах)
11. [Непрерывная интеграция и проверка качества кода](#11-непрерывная-интеграция-и-проверка-качества-кода)
12. [Контейнеры, окружение разработки и публикация](#12-контейнеры-окружение-разработки-и-публикация)
13. [Использование ИИ и документация проектирования промптов](#13-использование-ии-и-документация-проектирования-промптов)
14. [Журнал коммитов](#14-журнал-коммитов)
15. [Ссылки на макеты и исходный код](#15-ссылки-на-макеты-и-исходный-код)
16. [Заключение](#16-заключение)

---

## 1. Введение и соответствие заданию

Цель работы — завершить серверное приложение CampusMeet, разработать веб- и мобильное приложение с адаптивной вёрсткой, интегрировать их с API (ЛР4 и ЛР7) и MCP-сервером, обеспечить доступность, автоматическую сборку и проверку качества кода.

Входные данные — результаты предыдущих работ: персоны и сценарии (ЛР1–2), требования и User Stories (ЛР3), контракт OpenAPI, схема БД и MCP MVP (ЛР4), дизайн-система и макеты Figma (ЛР5), результаты юзабилити-оценки (ЛР6), FastAPI-сервер (ЛР7).

| № | Требование задания | Где выполнено | Подтверждение |
|:-:|:--|:--|:--|
| 1–2 | Завершить бекенд: хранение в БД, сессии, аутентификация, валидация | CampusMeet-Server: `auth.py`, `services.py`, `app.py`, миграция `008_lab8` | раздел 3; 76 тестов, покрытие 87 % |
| 3 | Адаптивная вёрстка веб-приложения, Chrome/Firefox/Safari, mobile-first, БЭМ/CSS-модули, `picture`, `clamp()`, 320–1920 px, тач-цели, safe-area | CampusMeet-Web (Next.js 16) | разделы 6, 9, 10 |
| 4 | Мобильное приложение, мобильные сценарии, офлайн-режим | CampusMeet-Mobile (Expo SDK 58) | раздел 7 |
| 5 | Карточки, списки, фильтры, основные страницы, формы, «корзина» | афиша, карточка, билеты, «Моя программа», кабинет организатора | разделы 6–7 |
| 6 | Интеграция с API, загрузка/ошибки/JWT, документация и проверка API | `lib/api.ts`, Swagger, `openapi.lab8.json`, Bruno/Postman ЛР4, smoke-тест | разделы 4, 8 |
| 7 | MCP с подключением к БД, проверка Inspector, чат-бот или рекомендации по ИИ-агенту | `mcp_server.py`, `inspector_check.sh`, `/assistant` | раздел 5 |
| 8 | Контраст ≥ 4.5:1, клавиатура, `:focus-visible`, label/input, alt, h1–h3, W3C, Lighthouse ≥ 90, тёмная тема, reduced motion | весь веб-клиент | раздел 9 |
| 9–10 | GitHub Actions, проверка качества (Semgrep / SonarCloud), тесты, сборка только после них | `.github/workflows/ci.yml` в 4 репозиториях | раздел 11 |
| 11 | Отчёт: вклад, коммиты, ссылки, скриншоты, архитектура, демонстрация | этот документ, портал `pages/lab8.html` | разделы 2, 10, 14, 15 |

---

## 2. Распределение работ и вклад участников

Работа разделена поровну по **вертикальным срезам**: каждый участник ведёт одну пользовательскую функцию целиком — сервер, веб и мобильное приложение — и одно общее направление. Так у всех одинаковый объём и сопоставимый вклад во все три репозитория с кодом, а на защите каждый может объяснить функцию от базы данных до экрана.

| Участник | Срез (сервер → веб → мобильное) | Общее направление | Доля |
|:--|:--|:--|:-:|
| **Минчук Станислав** | **«Аккаунт и сессии»:** `auth.py` (PBKDF2, JWT, refresh-сессии), профиль и сеансы в API → `AuthProvider`, API-клиент с обновлением токена, `/login`, `/register`, `/profile` → вход и регистрация, SecureStore, экран профиля | инфраструктура: Dockerfile веба, Docker Compose, Render, Vercel, EAS | 33 ⅓ % |
| **Иванова Виктория** | **«Афиша и мероприятия»:** каталог, фильтры, CRUD с `If-Match`, программа, статистика организатора → афиша, страница мероприятия, кабинет организатора, редактор программы → вкладка «Афиша» и карточка мероприятия | доступность и QA: Lighthouse, W3C, кросс-браузерные скриншоты, e2e Playwright | 33 ⅓ % |
| **Шварцман Дидар** | **«Билеты, вход и ИИ»:** регистрация и лист ожидания, «Моя программа», офлайн-манифест и пакетный чекин, MCP-сервер и ассистент → билеты с QR, «Моя программа», страница ассистента → пропуск, программа, сканер с офлайн-очередью | CI/CD (GitHub Actions, Semgrep, SonarCloud), отчёт и портал | 33 ⅓ % |

Матрица RACI (R — исполняет, A — отвечает за результат, C — консультирует, I — информируется):

| Задача | Минчук С. | Иванова В. | Шварцман Д. |
|:--|:-:|:-:|:-:|
| Аутентификация, сессии, профиль (сервер, веб, мобильное) | **A/R** | C | C |
| Каталог, мероприятия, кабинет организатора (сервер, веб, мобильное) | C | **A/R** | C |
| Билеты, программа, офлайн-чекин (сервер, веб, мобильное) | C | C | **A/R** |
| MCP-сервер, Inspector, ассистент | C | I | **A/R** |
| Дизайн-токены и общие компоненты клиентов | R | **A** | R |
| Доступность, Lighthouse, W3C, e2e | R | **A/R** | R |
| Docker, Compose, публикация | **A/R** | I | C |
| CI/CD, Semgrep, SonarCloud | C | I | **A/R** |
| Отчёт и портал | R | R | **A/R** |

---

## 3. Серверное приложение: завершение бекенда

### 3.1. Что добавлено к ЛР7

| Было в ЛР7 | Стало в ЛР8 |
|:--|:--|
| демо-токены `demo-*` без пароля | регистрация и вход по email/паролю; JWT HS256 (15 мин) + refresh-токен (14 дней) с ротацией; logout, список сеансов, смена пароля |
| 12 маршрутов | **37 операций** на 28 путях (Swagger `/docs`, выгрузка `api/openapi.lab8.json`) |
| у события нет описания и тегов | `description`, `tags`, `cover`, площадка, счётчики записи/очереди/проходов |
| нет программы | программа мероприятия и «Моя программа» с пересечениями |
| нет кабинета | мероприятия организатора, статистика, участники, CRUD с `If-Match` |
| только онлайн-чекин | офлайн-манифест и пакетная синхронизация сканов |
| MCP на отдельной БД, 5 tools | MCP на общей БД, 11 tools, проверен Inspector |
| 54 теста | **76 тестов**, покрытие **86.7 %** (порог в CI — 80 %) |

### 3.2. Хранение данных

Физическая модель ЛР4 (17 таблиц) сохранена. Миграция ЛР8 идемпотентна и применяется при каждом старте (SQLite, `Lab8Services.migrate`); для PostgreSQL есть файл `database/migrations/008_lab8.postgresql.sql`:

* `events`: новые столбцы `description`, `tags`, `cover`;
* `user_sessions`: `id`, `user_id`, `refresh_token_hash` (SHA-256, сам токен не хранится), `user_agent`, `created_at`, `last_used_at`, `expires_at`, `revoked_at`.

Миграция на PostgreSQL 16 проверена дважды подряд: повторный запуск выдаёт только `NOTICE … already exists, skipping`, итог — 18 таблиц. В CI этот шаг выполняется на каждом push.

### 3.3. Аутентификация и сессии

```mermaid
sequenceDiagram
    participant C as Клиент (Web / Mobile)
    participant A as FastAPI
    participant DB as SQLite
    C->>A: POST /auth/login {email, password}
    A->>DB: SELECT users WHERE email
    A->>A: PBKDF2-SHA256 (210 000 итераций), compare_digest
    A->>DB: INSERT user_sessions (sha256(refresh))
    A-->>C: access JWT {sub, role, sid, exp=15m} + refresh
    C->>A: GET /me (Bearer access)
    A->>A: проверка подписи, exp, iss
    A->>DB: user_sessions.revoked_at IS NULL?
    A-->>C: 200 профиль
    Note over C,A: access истёк → 401 TOKEN_EXPIRED
    C->>A: POST /auth/refresh {refresh}
    A->>DB: найти по хэшу, проверить срок, выдать новый refresh (ротация)
    A-->>C: новая пара токенов, клиент повторяет запрос
    C->>A: POST /auth/logout
    A->>DB: revoked_at = now() → все access с этим sid отклоняются (401 SESSION_REVOKED)
```

Решения и их причины:

* **Одинаковая ошибка** для неизвестного email и неверного пароля — исключает перебор аккаунтов (тест `test_login_rejects_wrong_password_without_enumeration`).
* **`sid` в JWT + проверка сессии** делают logout реальным: короткий access-токен нельзя использовать после выхода (`test_refresh_rotation_and_logout_revokes_tokens`).
* **Смена пароля** завершает все остальные сеансы.
* Демо-токены ЛР4 сохранены для MCP и регрессионных тестов, отключаются переменной `CAMPUSMEET_ALLOW_DEMO_TOKENS=0`.
* CORS ограничивается `CAMPUSMEET_CORS_ORIGINS`; заголовки безопасности: `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`; на изменяющих запросах — `Cache-Control: no-store`.

### 3.4. Валидация и формат ошибок

Входные данные описаны моделями Pydantic v2: email-шаблон, пароль не короче 8 символов с буквами и цифрами, slug `^[a-z0-9-]+$`, перечисления типов и статусов, лимиты длины и количества. Ошибки валидации приводятся к единому виду с ошибками по полям — клиенты подсвечивают нужное поле без разбора текста:

```json
{ "status": 422, "code": "VALIDATION_ERROR", "message": "Пароль должен содержать буквы и цифры",
  "errors": { "email": "String should match pattern …", "password": "…" } }
```

Бизнес-ошибки возвращают устойчивые коды (`QUOTA_EXHAUSTED`, `ALREADY_REGISTERED`, `VERSION_CONFLICT`, `CAPACITY_CONFLICT`, `OUTSIDE_EVENT`, `SESSION_REVOKED`…), по которым клиенты показывают понятные сообщения.

### 3.5. Тестирование сервера

| Набор | Тестов | Что проверяет |
|:--|:-:|:--|
| `test_lab4.py` | 35 | контракт OpenAPI, инварианты БД, конкурентная регистрация, MCP stdio |
| `test_lab7.py` | 19 | REST ЛР7: квоты, лист ожидания, идемпотентность, HMAC-билеты, чекин |
| `test_lab8.py` | 22 | пароли, JWT (подделка, истечение), ротация refresh, logout, смена пароля, валидация, фильтры каталога, CRUD с `If-Match`, программа и пересечения, офлайн-пакет, статистика, ассистент, MCP на общей БД, MCP с JWT |
| **Итого** | **76** | `pytest --cov`: **86.71 %** |

Дополнительно `scripts/smoke_http.py` проверяет живой контейнер: регистрация, повтор с тем же `Idempotency-Key`, доступ к чужому билету (403), чекин и повторный чекин (409), вход по паролю → `/me` → logout → 401.

---

## 4. Документация и проверка API

* **Swagger UI / ReDoc** — `/docs`, `/redoc`; для каждой операции указаны теги, описания и схемы.
* **`api/openapi.lab8.json`** — выгрузка реализации, генерируется `scripts/export_openapi_lab8.py`; CI проверяет, что файл актуален.
* **Контракт ЛР4** (`api/openapi.json`, коллекции Bruno и Postman, матрица маршрутов) не изменился, совместимость подтверждают тесты ЛР4.

Основные запросы ЛР8:

| Сценарий | Запрос | Ответ |
|:--|:--|:--|
| Регистрация | `POST /auth/register {email, password, full_name}` | 201, пара токенов, профиль |
| Вход | `POST /auth/login` | 200 / 401 `INVALID_CREDENTIALS` |
| Обновление | `POST /auth/refresh {refresh_token}` | 200 / 401 `INVALID_REFRESH_TOKEN` |
| Каталог | `GET /events?q=&event_type=&tag=&only_available=&upcoming=&sort=&page=&limit=` | страница событий |
| Карточка | `GET /events/{id}` (+ JWT → `my_ticket`, `can_manage`) | событие, `ETag` |
| Изменение | `PUT /events/{id}` + `If-Match: "2"` | 200 / 412 / 428 |
| «Корзина» | `PUT/DELETE /me/schedule/{item_id}`, `GET /me/schedule` | программа с `conflicts_with` |
| Запись | `POST /events/{id}/registrations` + `Idempotency-Key` | 201 билет или очередь |
| Офлайн-чекин | `GET /events/{id}/offline-manifest`, `POST /events/{id}/check-in-batches` | результаты по каждому скану |
| Кабинет | `GET /me/events`, `GET /events/{id}/stats`, `GET /events/{id}/attendees` | данные организатора |

---

## 5. MCP-сервер и ИИ-ассистент

### 5.1. Завершение MCP-сервера (проектировался в ЛР4)

* **Подключение к БД проекта**: по умолчанию тот же файл, что и у API (`CAMPUSMEET_DB`). Тест `test_mcp_lab8_tools_share_database` показывает, что доклад, добавленный агентом через MCP, сразу виден в `GET /me/schedule` REST API.
* **Идентичность** задаётся при запуске (`--token` или `CAMPUSMEET_MCP_TOKEN`): JWT пользователя или демо-токен. Агент не может передать `user_id`, SQL или путь к файлу; все вызовы пишутся в `agent_audit_log`.
* **Примитивы**: 11 tools (`list_events`, `get_event_details`, `check_event_capacity`, `get_event_schedule`, `register_for_event`, `cancel_ticket`, `get_ticket`, `list_my_tickets`, `get_my_schedule`, `add_to_my_schedule`, `remove_from_my_schedule`), 4 resources (`events://upcoming`, `tickets://mine`, `schedule://mine`, `policy://ticket-cancellation`) + шаблон `events://{event_id}`, 2 prompts (`plan_visit`, `cancel_registration`). Аннотации `readOnlyHint` и `destructiveHint` подсказывают клиенту, какие действия требуют подтверждения.

### 5.2. Проверка официальным MCP Inspector

`scripts/inspector_check.sh` запускает `npx @modelcontextprotocol/inspector --cli` против отдельного процесса сервера: `tools/list` (11 инструментов), `resources/list`, `prompts/list`, `tools/call` для поиска, программы, регистрации и списка билетов, а также `resources/read`. Протокол сохранён в `CampusMeet-Server/evidence/mcp-inspector-lab8.txt`; в CI шаг повторяется на каждом push. Пример ответа на регистрацию через Inspector:

```json
{"content":[{"type":"text","text":"{\"id\": \"tkt-27bd…\", \"event_id\": \"ev-mobile-lecture-2027\", \"status\": \"registered\", \"qr_payload\": \"v1.tkt-27bd….usr-artem-001.3dd5…\"}"}], "isError": false}
```

### 5.3. Чат-бот в интерфейсе и рекомендации по ИИ-агенту

Страница **«Ассистент»** веб-приложения содержит:

1. **Встроенный чат-бот** (`POST /api/v1/assistant/chat`). Он распознаёт намерения: поиск по типу или теме, свободные места, мои билеты, моя программа, подключение агента. Данные берутся из тех же функций хранилища, что использует MCP; в ответе указан инструмент-источник. Бот **ничего не записывает сам**: для записи он показывает карточки мероприятий, а действие пользователь подтверждает кнопкой. Это правило «человек подтверждает побочные эффекты» из проектирования ЛР4. Внешний ключ LLM не нужен.
2. **Инструкции «Подключить своего ИИ-агента»**: готовые конфигурации для Claude Desktop (`claude_desktop_config.json`), Cursor (`.cursor/mcp.json`) и команда для MCP Inspector, кнопка копирования, правила безопасности токена.

---

## 6. Веб-приложение: адаптивная вёрстка

### 6.1. Стек и структура

Next.js 16 (App Router, React 19, Server Components), TypeScript, CSS Modules + глобальные дизайн-токены (custom properties), SWR, `lucide-react` (SVG-иконки), `qrcode`.

| Страница | Рендеринг | Содержимое |
|:--|:--|:--|
| `/` Афиша | сервер (ISR 15 с) + клиентские фильтры | группировка по месяцам, крупная дата антиквой, обложка, заполненность |
| `/events/[id]` | сервер + клиентские «острова» | описание, теги, панель записи, программа со звёздочками |
| `/tickets` | клиент (JWT) | QR-билеты, позиция в очереди, архив, отмена с подтверждением |
| `/schedule` | клиент | «Моя программа» по дням, пересечения |
| `/assistant` | статический + клиент | чат и подключение агента |
| `/organizer…` | клиент (роль) | KPI, таблица, редактор события и программы, участники, статистика |
| `/login`, `/register`, `/profile` | сервер + клиент | формы с валидацией, сеансы, выход |

### 6.2. Дизайн

Дизайн-система ЛР5: монохромная редакционная основа (белый, чернильный `#0d0d0d`, тонкие разделители `#e5e5e5`) и изумрудный цвет только для состояний «можно записаться / вы записаны». Тёмная тема — ночной `#0f172a` из варианта «Deep Tech». Отступления от макета с обоснованием:

* **Шрифт заголовков**: Newsreader не содержит кириллицы, поэтому выбрана близкая книжная антиква **Literata**.
* **Изумрудный текст**: `#10b981` на белом даёт контраст 2.5:1 (в отчёте ЛР5 ошибочно указано 4.6:1). Для текста используется `#047857` (5.5:1), а `#10b981` остаётся для заливок и графики.
* **Афиша как печатная программа**: левая колонка с крупной датой. Это единственный выразительный элемент страницы, остальное нарочно сдержанное.

### 6.3. Требования к вёрстке

| Требование | Реализация |
|:--|:--|
| mobile-first, meta viewport | базовые стили — для телефона, `min-width` media queries (36/48/56/64 em); `viewport-fit=cover` |
| Grid / Flexbox | строки афиши, страница события (2 колонки ≥ 64 em), кабинет, формы |
| container/media queries | media queries; горизонтальная прокрутка чипов на телефоне, перенос на ≥ 48 em |
| Методология | CSS Modules (локальные классы на компонент) + `globals.css` с токенами и примитивами `.btn`, `.input`, `.badge` |
| Переменные | цвета, шрифты, шкала `--step-*`, отступы `--s-*`, радиусы, высоты шапки и навбара, safe-area |
| Адаптивная графика | `<picture>`: AVIF → WebP, `srcset` 480/960/1440 w, `sizes`, `loading="lazy"`, у LCP-изображения `fetchpriority="high"` и `preload`; иконки — SVG |
| Резиновая типографика | `clamp()` для шкалы `--step--1 … --step-4` и отступа `--gutter` |
| Нет горизонтального скролла 320–1920 px | проверяется скриптом скриншотов и e2e-тестом во всех трёх движках |
| Тач-цели ≥ 44×44 | `--tap: 44px` для кнопок, чипов, полей, пунктов навигации |
| `env(safe-area-inset-*)` | шапка, нижняя навигация, боковые отступы контейнера |
| Без zoom-jank | поля ввода ≥ 16 px (iOS не приближает), `touch-action: manipulation`, pinch-zoom не запрещён |
| Фиксированные шапка и нижняя навигация | `position: sticky` шапка; `position: fixed` таб-бар < 900 px с отступом контента |

### 6.4. Сценарии и формы

* **Фильтры афиши** — обычная GET-форма (работает без JS). С JS изменения сразу попадают в URL через `router.replace`, состояние элементов обновляется оптимистично (`useOptimistic`), а список рендерит сервер. Ссылкой с фильтрами можно поделиться.
* **Запись** — кнопка меняется по состоянию: «Записаться» / «Встать в лист ожидания» / «Открыть билет» / «Отменить запись». Каждая попытка отправляет новый `Idempotency-Key`. Ошибки показываются понятным текстом, например «Места закончились, пока вы смотрели страницу…».
* **«Моя программа»** (аналог корзины) — звёздочки с оптимистичным обновлением и откатом при ошибке.
* **Формы** — `label`/`input` связаны, ошибки выводятся рядом с полем (`aria-invalid`, `aria-describedby`), фокус переходит на первое ошибочное поле. Ошибки сервера по полям (`errors`) отображаются в тех же местах.
* **Подтверждение необратимых действий** — нативный `<dialog>`: ловушка фокуса, закрытие по Esc, неактивный фон.

---

## 7. Мобильное приложение

### 7.1. Стек

Expo SDK 58, React Native 0.88.1, Expo Router, TypeScript, React Compiler. Модули: `expo-secure-store` (токены в Keychain/Keystore), AsyncStorage (офлайн-кэш), `expo-camera` (сканер QR), `expo-haptics`, `react-native-qrcode-svg`. Всё работает в Expo Go без отдельной сборки; для APK подготовлен профиль EAS `preview`.

### 7.2. Навигация и экраны

| Вкладка | Экраны | Мобильная адаптация сценариев |
|:--|:--|:--|
| Афиша | список → карточка | pull-to-refresh, поиск и фильтры по загруженному каталогу (работают офлайн), запись в одно касание с haptic-откликом |
| Билеты | список → полноэкранный пропуск (modal) | QR из кэша без сети, «AMOLED»-фон для контраста на сканере, подсказка про яркость |
| Программа | секции по дням | удаление касанием, предупреждение о пересечениях |
| Профиль | вход/регистрация → профиль → сканер | клавиатура «email», переход между полями по «Далее», автозаполнение паролей; сканер для волонтёров и организаторов |

На iOS и Android используется `NativeTabs` — системный таб-бар (UITabBarController / BottomNavigationView). В web-сборке — своя нижняя панель с отступом safe-area.

### 7.3. Офлайн-режим

```mermaid
flowchart LR
    subgraph Онлайн
      A[GET /events, /me/tickets] -->|ответ| C[(AsyncStorage кэш)]
      M[GET /offline-manifest] --> MF[(манифест билетов)]
    end
    subgraph Без сети
      C --> UI[Афиша, билеты, QR-пропуск + баннер «Нет сети — данные от HH:MM»]
      S[Скан QR] --> V{verifyOffline}
      MF --> V
      V -->|в манифесте и не использован| Q[(очередь сканов)]
      V -->|нет / повтор| D[Отказ]
    end
    Q -->|сеть вернулась| B[POST /check-in-batches] --> R[GRANTED / DENIED по каждому скану]
```

Правила офлайн-проверки вынесены в чистый модуль `scan-rules.ts` и покрыты unit-тестами: повторный проход, неизвестный код, отсутствие манифеста. Сервер при синхронизации помечает записи `verification_mode = offline_sync`.

### 7.4. Проверка

`expo-doctor` — 20/20; `tsc`, ESLint (`eslint-config-expo`) и Vitest проходят. Hermes-бандлы собираются: iOS 3.4 МБ, Android 3.8 МБ. Web-сборка проверена в Playwright на iPhone 15 Pro и Pixel 7, в светлой и тёмной теме (раздел 10).

---

## 8. Архитектура клиентской части и логика взаимодействия с API

```mermaid
flowchart TB
    subgraph Web["CampusMeet-Web (Next.js 16)"]
      RSC[Server Components<br/>афиша, карточка] -->|fetch + ISR 15 с| SAPI[SERVER_API_BASE]
      CC[Client Components<br/>запись, билеты, кабинет] --> SWR[SWR кэш] --> WC[lib/api.ts]
      WC -->|Bearer, refresh, ApiError| PAPI[NEXT_PUBLIC_API_BASE_URL]
      AUTH[AuthProvider<br/>localStorage] --- WC
    end
    subgraph Mobile["CampusMeet-Mobile (Expo)"]
      SCR[Экраны Expo Router] --> UR[useResource<br/>stale-while-revalidate] --> MC[lib/api.ts]
      UR --- AS[(AsyncStorage)]
      MC --- SS[(SecureStore)]
      SCN[Сканер] --> OS[offline-scans.ts]
    end
    subgraph Server["CampusMeet-Server (FastAPI)"]
      API[REST /api/v1] --> ST[Store + Lab8Services]
      CHAT[/assistant/chat/] --> ST
      MCP[MCP stdio] --> ST
      ST --> DB[(SQLite / PostgreSQL)]
    end
    SAPI --> API
    PAPI --> API
    MC --> API
    LLM[Claude Desktop / Cursor / Inspector] --> MCP
```

Общие принципы обоих клиентов:

1. **Один API-клиент** на приложение: JSON, Bearer-токен, таймаут (mobile), приведение ошибок к `ApiError {status, code, message, errors}`, сетевые сбои — `NETWORK_ERROR`.
2. **Прозрачное обновление токена**: при `401 TOKEN_EXPIRED` клиент один раз вызывает `/auth/refresh` (параллельные запросы ждут общий промис) и повторяет запрос. При `SESSION_REVOKED` или `INVALID_TOKEN` токены удаляются и интерфейс переходит в гостевой режим.
3. **Состояния загрузки и ошибок**: скелетоны на месте будущего контента (без сдвига вёрстки), сообщения об ошибке с указанием, как исправить, пустые состояния с действием («Открыть афишу»), `aria-live` для результатов.
4. **Оптимистичные обновления** для звёздочек и удаления из программы с откатом при ошибке.
5. **Типы** (`lib/types.ts`) и форматирование (`lib/format.ts`) общие для web и mobile: одинаковые подписи статусов, склонения и часовой пояс Europe/Minsk.

---

## 9. Доступность и качество

### 9.1. Доступность

| Требование | Реализация |
|:--|:--|
| Контраст ≥ 4.5:1 | основной текст 19.4:1, вторичный `#525252` 7.8:1, третичный `#6b6b6b` 5.3:1, изумрудный текст `#047857` 5.5:1; в тёмной теме текст `#c2c8d2`/`#9aa3b2` на `#0f172a` ≥ 7:1 |
| Клавиатура, `:focus-visible` | skip-link «Перейти к содержимому», видимый контур 2 px, вся строка афиши кликабельна через один фокусируемый `<a>` с подсветкой строки (`:has(:focus-visible)`), нативные `<dialog>`, `<select>`, радио-чипы |
| label/input | у каждого поля `<label for>`; группы — `<fieldset>/<legend>`; ошибки — `aria-invalid` + `aria-describedby` |
| alt | обложки декоративные (`alt=""`), у QR-кодов `role="img"` с названием мероприятия, у иконок `aria-hidden`, у иконочных кнопок есть `aria-label` |
| Заголовки h1–h3 | один h1 на страницу, h2 — месяцы и разделы, h3 — карточки |
| Тёмная тема | `prefers-color-scheme` + ручной переключатель (сохраняется без мерцания) |
| Анимации | только ответ на действие (диалог, скелетон); при `prefers-reduced-motion` отключаются |
| Mobile | `accessibilityRole`, `accessibilityState`, `accessibilityLabel`, `accessibilityLiveRegion`; тач-цели 44–48 pt |

### 9.2. Lighthouse (mobile, simulated throttling)

| Страница | Performance | Accessibility | Best Practices | SEO | LCP | CLS | TBT |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| `/` | 99 | 100 | 100 | 100 | 0.8 s | 0 | 140 ms |
| `/events/ev-hackathon-2026` | 97 | 100 | 100 | 100 | 0.8 s | 0 | 190 ms |
| `/assistant` | 100 | 100 | 100 | 100 | 0.9 s | 0 | 60 ms |
| `/login` | 100 | 100 | 100 | 100 | 0.9 s | 0.001 | 70 ms |
| `/tickets` | 99 | 100 | 100 | 100 | 0.6 s | 0 | 150 ms |
| `/schedule` | 100 | 100 | 100 | 100 | 0.6 s | 0 | 90 ms |

Полные отчёты: `docs/assets/lab8/qa/lighthouse-catalogue.html`, `lighthouse-event.html`. Путь к этим числам описан в разделе 13.3: первый замер дал Performance 81–89.

### 9.3. Валидация HTML (W3C)

Проверка выполнена **W3C Nu Html Checker** (vnu.jar — движок validator.w3.org/nu) на серверном HTML 11 страниц, включая 404: **0 ошибок, 0 предупреждений**. Первая проверка нашла 2 ошибки на странице ассистента (`aria-label` на `div` без роли; `role` у `figure` с `figcaption`); обе исправлены. Скрипт `npm run validate:html` выполняется в CI. Результат: `docs/assets/lab8/qa/w3c-validation.md`.

### 9.4. Автотесты клиентов

| Набор | Количество | Окружение |
|:--|:-:|:--|
| Web unit (Vitest) | 14 | форматирование и склонения, API-клиент (refresh, отзыв сессии, ошибки, 204), валидация форм, генерация ключей без `crypto.randomUUID` |
| Web e2e (Playwright) | 5 сценариев × 2 проекта = 10 | мобильный Chromium (Pixel 7), Firefox desktop |
| Web e2e WebKit | 5 | iPhone 15 Pro в Docker-образе Playwright |
| Mobile unit (Vitest) | 4 | офлайн-чекин (выдача и отказы), валидация форм, общие форматтеры |

Ключевой e2e-сценарий — **регистрация → запись на мероприятие → QR-билет → отмена через диалог** — проходит во всех трёх движках.

---

## 10. Скриншоты на разных устройствах и в разных браузерах

Скриншоты сняты скриптами (`CampusMeet-Web/scripts/screenshots.mjs`, `CampusMeet-Mobile/scripts/screenshots.mjs`) для 7 страниц × 3 ширины (360, 768, 1440 px) × 3 браузера: **Google Chrome 158**, **Firefox 159**, **WebKit 27.2** (движок Safari). На Fedora WebKit не запускается из-за отсутствующих системных библиотек, поэтому для него поднимается Docker-стек `e2e/compose.webkit.yaml`. Во всех 63 комбинациях скрипт подтвердил отсутствие горизонтального скролла. Все файлы — в `docs/assets/lab8/screenshots/`.

**Афиша: Chrome, Firefox, WebKit (строки) на 360 и 768 px (столбцы)**

![Афиша в трёх браузерах](../assets/lab8/sheet-browsers-catalogue.webp)

**Страница мероприятия**

![Страница мероприятия в трёх браузерах](../assets/lab8/sheet-browsers-event.webp)

**Билеты с QR-кодами**

![Билеты в трёх браузерах](../assets/lab8/sheet-browsers-tickets.webp)

**Desktop 1440 px: афиша в Chrome, Firefox, WebKit и кабинет организатора**

![Desktop](../assets/lab8/sheet-desktop.webp)

**Мобильное приложение: iPhone 15 Pro (светлая тема) и Pixel 7 (тёмная тема и другие экраны)**

![Мобильное приложение](../assets/lab8/sheet-mobile-app.webp)

---

## 11. Непрерывная интеграция и проверка качества кода

В каждом репозитории — `.github/workflows/ci.yml`. Сборка выполняется **только после** прохождения проверки качества и тестов (`needs:`). Все сторонние action-ы закреплены по SHA коммита. Workflow-файлы проверены `actionlint` (0 замечаний).

```mermaid
flowchart LR
    P[push / PR] --> Q[quality<br/>lint, types, Semgrep,<br/>audit, SonarCloud*]
    P --> T[tests<br/>unit, e2e, MCP,<br/>PostgreSQL, W3C]
    Q --> B[build<br/>Docker-образ / бандлы]
    T --> B
    B --> D[deploy*<br/>Render hook / EAS]
```

| Репозиторий | quality | tests | build / deploy |
|:--|:--|:--|:--|
| Server | Ruff, Flake8, **Semgrep** (`p/default`, блокирующий), pip-audit, SonarCloud* | pytest (покрытие ≥ 80 %), актуальность контрактов и `openapi.lab8.json`, MCP-клиент, **MCP Inspector**, схема и миграция PostgreSQL | Docker-образ + HTTP smoke → Render deploy hook* |
| Web | ESLint, tsc, Vitest, npm audit (high), **Semgrep** (`p/default`, `p/react`), SonarCloud* | API из CampusMeet-Server + Playwright + W3C vnu | Docker-образ и проверка запуска |
| Mobile | ESLint, tsc, Vitest, expo-doctor, **Semgrep**, SonarCloud* | — | Hermes-бандлы iOS/Android + web-артефакт → EAS APK* |
| CampusMeet | — | проверка контрактов, ссылок, диаграмм | — |

\* Выполняется, если в репозитории заданы секреты `SONAR_TOKEN` (+ переменная `SONAR_ORGANIZATION`), `RENDER_DEPLOY_HOOK`, `EXPO_TOKEN`. Без них шаг пропускается с пояснением, остальная сборка остаётся блокирующей.

**Выбор инструмента.** Задание разрешает SonarQube, Codacy, Snyk, DeepSource «или другой» инструмент. Основной блокирующий инструмент — **Semgrep**: работает без аккаунта и токенов, поэтому проверка гарантированно выполняется на каждом push. SonarCloud подключается дополнительно при наличии токена (`sonar-project.properties` есть во всех репозиториях; для сервера передаётся покрытие `coverage.xml`).

Первый прогон Semgrep на сервере нашёл 16 замечаний. Все исправлены, повторный прогон — 0:

| Находка | Решение |
|:--|:--|
| 9 × незакреплённые теги action-ов (`@v4`) | закрепление по SHA с комментарием версии |
| SQL со вставкой имени таблицы `f"SELECT … FROM {table}"` | allow-list `TABLES` + `ValueError` |
| `UPDATE`/`INSERT`, собранные конкатенацией из списка полей | переписаны на литеральные запросы с плейсхолдерами |
| условно собранный SQL в `organizer_events` | два литеральных запроса |
| `ALTER TABLE … {name}` в миграции | значения только из константы; подавление с обоснованием в комментарии |
| `urlopen` с динамическим URL в smoke-скрипте | проверка схемы `http(s)` при разборе аргументов |

---

## 12. Контейнеры, окружение разработки и публикация

* **Локальное окружение**: `docker compose up --build` в CampusMeet-Server поднимает `api` (FastAPI, healthcheck) и `web` (Next.js standalone, healthcheck, зависит от здорового API). Web рендерит страницы на сервере, обращаясь к API по имени сервиса (`API_INTERNAL_URL=http://api:8000/api/v1`). Профили `database` (PostgreSQL 16 со схемой ЛР4) и `quality` (SonarQube).
* **Проверка стека**: оба контейнера в статусе `healthy`; изнутри web-контейнера `GET http://api:8000/api/v1/health` → `{"status":"ok","version":"1.1.0-lab8"}`, серверный HTML афиши содержит события из API.
* **Образ Web**: многоэтапная сборка (`deps` → `build` → `runtime`), BuildKit-кэш npm, запуск от непривилегированного пользователя `app` (uid 1001), размер 321 МБ.
* **Облако**: `render.yaml` — Blueprint для API (секрет JWT генерирует Render, CORS ограничен доменом Vercel), деплой запускает CI после всех проверок; `vercel.json` — веб-клиент; `eas.json` — сборки мобильного приложения.

**Публикация в облаке (выполнена):**

| Компонент | Платформа | Адрес |
|:--|:--|:--|
| API (FastAPI, Docker) | Render, Frankfurt, free | https://campusmeet-api.onrender.com/api/v1 · Swagger: https://campusmeet-api.onrender.com/docs |
| Веб-приложение (Next.js) | Vercel | https://campusmeet-web.vercel.app |
| Мобильное приложение, web-сборка | Vercel | https://campusmeet-mobile.vercel.app |
| Мобильное приложение, Android APK | EAS Build (`preview`, облачный API) | [страница сборки](https://expo.dev/accounts/silkfinik/projects/campusmeet/builds/92541cba-a1b6-484e-9b1c-236ed9a96f0b) · [скачать APK](https://expo.dev/artifacts/eas/A2SCbI63nes-gG3LCg0EuCpFZm3hiLPuMwtDerewkt0.apk) |
| Мобильное приложение, нативно | Expo Go | `EXPO_PUBLIC_API_BASE_URL=https://campusmeet-api.onrender.com/api/v1 npx expo start --tunnel` |

Секрет JWT сгенерирован Render и не хранится в репозитории; CORS ограничен доменами Vercel и локальными адресами разработки. Работа облачного стенда подтверждена тем же набором e2e-тестов Playwright (10/10: регистрация, запись на мероприятие, QR-билет, отмена, ассистент), запущенным против `campusmeet-web.vercel.app` и `campusmeet-api.onrender.com`. Особенность бесплатного тарифа Render: сервис засыпает через 15 минут без запросов (первый ответ ~30 с), а база SQLite на эфемерном диске пересоздаётся с демо-данными при каждом деплое.

---

## 13. Использование ИИ и документация проектирования промптов

### 13.1. Какие части сгенерированы ИИ

В ЛР8 использовался ИИ-ассистент для программирования (Claude Code, модель Claude Opus) с доступом к файлам репозиториев, терминалу, Docker и Playwright. Принципы из задания: критическая проверка, конфиденциальность, итеративное уточнение.

| Часть | Доля ИИ | Как проверено |
|:--|:--|:--|
| Серверные модули `auth.py`, `services.py`, `assistant.py`, новые маршруты `app.py` | сгенерированы ИИ по постановке команды, доработаны итерациями | 22 новых теста + 54 регрессионных, Semgrep, ручная проверка через Swagger и curl, smoke-тест контейнера |
| MCP: новые инструменты и Inspector-скрипт | сгенерированы ИИ | официальный MCP Inspector, тест общей БД |
| Веб-приложение (компоненты, стили, скрипты QA) | сгенерированы ИИ по дизайн-системе ЛР5 | tsc, ESLint, Vitest, Playwright в 3 движках, Lighthouse, W3C, визуальная проверка скриншотов |
| Мобильное приложение | каркас создан `create-expo` через Expo agent CLI, экраны и логика — ИИ | tsc, ESLint, expo-doctor, Vitest, сборка Hermes-бандлов, скриншоты |
| CI, Dockerfile, конфигурации | сгенерированы ИИ | actionlint, локальный прогон Semgrep / pip-audit / npm audit, сборка образов, `docker compose` |
| Решения по дизайну, ролям, распределению работ, тексту отчёта | предложены ИИ, приняты командой | ревью команды |

**Конфиденциальность.** В контекст модели не передавались реальные пароли, токены и персональные данные. Используются только демо-аккаунты `*@example.invalid`, секреты JWT в примерах — учебные, производственные секреты задаются переменными окружения и секретами GitHub. На защите каждый участник объясняет и модифицирует код своей зоны (раздел 2).

### 13.2. Исходный промпт и декомпозиция

Исходный промпт команды:

> «Изучи внимательно задание в файле „ПЧМИ ЛабРабота8 2026-2027.pdf“. Выполни задания в полной мере в директориях соответствующих. Используй подходящие скиллы.»

Анализ вывода ИИ на первом шаге: ассистент прочитал задание и состояние репозиториев и выявил разрыв. В Web и Mobile было только по одному начальному коммиту, сервер ЛР7 работал на демо-токенах без паролей, а MCP-сервер по умолчанию использовал **другую базу**, чем API, — это противоречит требованию «MCP с подключением к базе данных проекта». На основе этого анализа работа была разбита на 7 этапов: бекенд → MCP → Web → Mobile → QA → CI → отчёт. Каждый этап закрывался только после проверок.

### 13.3. Итерации уточнения (реальный журнал)

| № | Вывод ИИ / проблема | Как обнаружено | Уточнение и итог |
|:-:|:--|:--|:--|
| 1 | Шрифт Newsreader из ЛР5 подключён для русских заголовков | проверка подмножеств Google Fonts: у Newsreader нет `cyrillic` | заменён на Literata (кириллица, оптические размеры); отступление описано в отчёте |
| 2 | Изумрудный `#10b981` использован как цвет текста | расчёт контраста: 2.5:1 < 4.5:1 | для текста `#047857` (5.5:1), `#10b981` — только заливки |
| 3 | Lighthouse Performance 81–89 (< 90) | замер по 6 страницам | разбор: LCP — обложка, «удлинённая» загрузкой 150 КБ шрифтов и JS. Шаги: Literata только 500, mono без preload, `inlineCss`, `preload` LCP-изображения, на телефоне — миниатюры 72 px вместо 16:9. Итог 97–100 |
| 4 | CLS 0.117 на `/login` | Lighthouse `layout-shifts` | `useSearchParams` переводил форму в клиентский рендер; параметр `next` передаётся с сервера, CLS 0.001 |
| 5 | Страница шире экрана на 360 px | скриншот: ширина документа 630 px | `<fieldset>` по умолчанию имеет `min-inline-size: min-content`; добавлен `min-inline-size: 0` |
| 6 | Переполнение на `/assistant` при 360 px | скрипт проверки ширины + трассировка DOM | столбцы grid `minmax(0, 1fr)`, чтобы прокручиваемые подсказки не расширяли колонку |
| 7 | e2e падал: клик по чипу не менял фильтр | Playwright | состояние радиокнопок ждало серверный ответ; добавлен `useOptimistic` — интерфейс реагирует сразу |
| 8 | Запись не работала в WebKit | e2e в Docker (`http://web:3000`) | `crypto.randomUUID` недоступен вне защищённого контекста (не HTTPS); добавлен `newKey()` с `getRandomValues` и тест |
| 9 | React Compiler: «Cannot call impure function» (`Date.now()` в рендере) | ESLint `react-hooks/purity` | время фиксируется в `useState(() => Date.now())` |
| 10 | Карточки Expo в web-сборке без стилей | скриншот мобильной сборки | `Link asChild` не передаёт функциональный `style` у `Pressable`; навигация через `router.push` |
| 11 | 2 ошибки W3C на странице ассистента | vnu.jar | `role="group"` для подсказок, `role="tabpanel"` вынесен с `figure` на обёртку |
| 12 | 16 находок Semgrep | SAST | см. раздел 11 |
| 13 | Smoke-тест падал на новом каталоге | запуск на свежей БД | первым в списке стало завершённое событие; тест выбирает открытое и проверяет вход/выход |

### 13.4. Финальный проверенный код (фрагменты)

Прозрачное обновление токена (Web, `src/lib/api.ts`):

```ts
if (response.status === 401 && access && !retried) {
  const problem = await toProblem(response.clone());
  if (problem.code === "TOKEN_EXPIRED" && (await refresh(base))) {
    return request<T>(path, options, true);      // один повтор с новым токеном
  }
  if (["TOKEN_EXPIRED", "SESSION_REVOKED", "INVALID_TOKEN"].includes(problem.code)) tokens.clear();
  throw new ApiError(problem);
}
```

Проверка сессии для каждого JWT (Server, `services.py`):

```python
claims = auth.decode_access_token(token)            # подпись, exp, iss, обязательные claims
session = conn.execute("SELECT revoked_at, expires_at FROM user_sessions WHERE id=? AND user_id=?",
                       (claims["sid"], claims["sub"])).fetchone()
if session is None or session["revoked_at"]:
    raise Problem(401, "SESSION_REVOKED", "Сессия завершена")
```

Офлайн-правило чекина (Mobile, `scan-rules.ts`):

```ts
const ticket = manifest.tickets.find((t) => t.qr_payload === payload || t.ticket_code === payload);
if (!ticket) return { kind: 'denied', reason: DENY.TICKET_NOT_FOUND, mode: 'offline' };
if (ticket.status === 'checked_in' || seen.includes(ticket.ticket_id)) return { kind: 'denied', reason: DENY.DENIED_ALREADY_USED, mode: 'offline' };
return { kind: 'granted', mode: 'offline', ticketCode: ticket.ticket_code };
```

Подробный разбор промптов всех лабораторных — в Wiki: `wiki/AI_Engineering_Prompts.md`.

---

## 14. Журнал коммитов

История до ЛР8 (`git shortlog`, все ветки):

| Репозиторий | Коммиты по авторам |
|:--|:--|
| CampusMeet | silkfinik / Stanislau Minchuk — 26, victoria — 15, Shvarsman — 15 |
| CampusMeet-Server | Shvarsman — 7 (включая слияния PR #1, #2), victoria — 3, silkfinik — 1 |
| CampusMeet-Web | silkfinik — 1, victoria — 1 |
| CampusMeet-Mobile | silkfinik — 1, victoria — 1 |

Работа ЛР8 выполнена в ветке `lab8` каждого из четырёх репозиториев (у каждой папки проекта свой git-репозиторий) и слита в `main` merge-коммитом; ветка `lab8` сохранена для истории. Коммиты оформлены по Conventional Commits и разбиты по задачам. Распределение работ между участниками — в разделе 2.

| Репозиторий | Коммит |
|:--|:--|
| CampusMeet-Server | `feat(api): add JWT auth, refresh sessions and Lab 8 endpoints` |
| CampusMeet-Server | `feat(mcp): share the API database and add schedule and ticket tools` |
| CampusMeet-Server | `test: cover auth, sessions, catalogue, check-in and MCP` |
| CampusMeet-Server | `docs(api): export OpenAPI of the implemented API` |
| CampusMeet-Server | `chore(infra): add web service to compose and update Render blueprint` |
| CampusMeet-Server | `ci: add Semgrep quality gate, MCP Inspector check and deploy job` |
| CampusMeet-Server | `docs: update README for Lab 8` |
| CampusMeet-Web | `chore: set up Next.js 16 with TypeScript and ESLint` |
| CampusMeet-Web | `feat: add design tokens, app shell and API client` |
| CampusMeet-Web | `feat: add login, registration and profile pages` |
| CampusMeet-Web | `feat: add catalogue and event pages with responsive covers` |
| CampusMeet-Web | `feat: add tickets, personal schedule and assistant pages` |
| CampusMeet-Web | `feat: add organizer dashboard and event editor` |
| CampusMeet-Web | `test: add unit, e2e and QA scripts` |
| CampusMeet-Web | `chore: add Dockerfile and Vercel config` |
| CampusMeet-Web | `ci: add quality gate, e2e and Docker build jobs` |
| CampusMeet-Web | `docs: rewrite README for Lab 8` |
| CampusMeet-Mobile | `chore: scaffold Expo SDK 58 app with Expo Router` |
| CampusMeet-Mobile | `feat: add API client, secure auth and offline cache` |
| CampusMeet-Mobile | `feat: add theme, UI kit and tab navigation` |
| CampusMeet-Mobile | `feat: add catalogue, event, tickets and schedule screens` |
| CampusMeet-Mobile | `feat: add profile and volunteer scanner with offline sync` |
| CampusMeet-Mobile | `test: add unit tests, screenshot script and EAS profiles` |
| CampusMeet-Mobile | `ci: add quality gate and bundle jobs` |
| CampusMeet-Mobile | `docs: rewrite README for Lab 8` |
| CampusMeet | `docs(lab8): add report and portal page` |
| CampusMeet | `docs(lab8): add screenshots and QA results` |
| CampusMeet | `docs(wiki): add Lab 8 prompt engineering section` |
| CampusMeet | `ci: pin action versions in docs workflow` |

---

## 15. Ссылки на макеты и исходный код

| Ресурс | Ссылка |
|:--|:--|
| Макеты Figma (ЛР5) | https://www.figma.com/design/2OnyJ5J50I6kueehY3VDXa |
| Документация и отчёты | https://github.com/fpmi-hci-2026/CampusMeet |
| Серверное приложение, API, MCP | https://github.com/fpmi-hci-2026/CampusMeet-Server |
| Веб-приложение | https://github.com/fpmi-hci-2026/CampusMeet-Web |
| Мобильное приложение | https://github.com/fpmi-hci-2026/CampusMeet-Mobile |

Облачные стенды: веб — https://campusmeet-web.vercel.app, мобильное (web-сборка) — https://campusmeet-mobile.vercel.app, API — https://campusmeet-api.onrender.com/docs.

Демонстрация работы приложений локально:

```bash
# 1. API + Web в контейнерах
cd CampusMeet-Server && docker compose up --build -d          # http://localhost:3000, http://localhost:8000/docs
# 2. Мобильное приложение
cd CampusMeet-Mobile && npm ci && npx expo start               # QR-код для Expo Go
# 3. ИИ-агент
npx @modelcontextprotocol/inspector python3 -m campusmeet.mcp_server --token demo-artem
```

Сценарий демонстрации: участник находит хакатон через фильтр, записывается, открывает QR-пропуск на телефоне без сети. Волонтёр сканирует его в офлайн-режиме и синхронизирует очередь. Организатор видит проход в статистике. Затем ассистент на сайте отвечает «Сколько мест на лекции про Expo?», а агент в MCP Inspector добавляет доклад в личную программу — изменение сразу видно на сайте.

---

## 16. Заключение

1. Серверное приложение завершено: аккаунты с паролями (PBKDF2), JWT с отзываемыми refresh-сессиями, единая валидация и формат ошибок, 37 операций REST API, миграция БД для SQLite и PostgreSQL. Покрытие тестами 86.7 %, 76/76 тестов проходят.
2. MCP-сервер работает на базе данных проекта, расширен до 11 инструментов, проверен официальным MCP Inspector, в том числе в CI. В интерфейс добавлены чат-бот и инструкции по подключению ИИ-агента.
3. Веб-приложение на Next.js реализует афишу, карточку, запись с листом ожидания, QR-билеты, личную программу, кабинет организатора и ассистента. Вёрстка mobile-first, адаптивная графика AVIF/WebP, резиновая типографика, тёмная тема. Lighthouse mobile: Performance 97–100, Accessibility/Best Practices/SEO — 100. HTML валиден по W3C, корректная работа подтверждена в Chrome, Firefox и WebKit на 360–1440 px.
4. Мобильное приложение на Expo адаптирует сценарии под касания: нативные вкладки, pull-to-refresh, haptics, полноэкранный пропуск. Офлайн-режим охватывает и участника (кэш, QR без сети), и волонтёра (манифест, очередь сканов, пакетная синхронизация).
5. Во всех репозиториях настроены GitHub Actions: блокирующая проверка качества (Semgrep, линтеры, аудит зависимостей, SonarCloud при наличии токена) и тесты предшествуют сборке. Найденные анализатором проблемы исправлены.
6. Задокументирован процесс работы с ИИ: исходный промпт, анализ вывода, 13 итераций уточнения с реальными дефектами и финальный проверенный код.
