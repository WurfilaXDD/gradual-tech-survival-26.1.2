# ⚙️ Gradual Tech Survival `26.1.2`

![Minecraft](https://img.shields.io/badge/Minecraft-26.1.2-4CAF50?style=for-the-badge)
![NeoForge](https://img.shields.io/badge/NeoForge-26.1.2.130-E67E22?style=for-the-badge)
![Version](https://img.shields.io/badge/Version-1.3.0-38BDF8?style=for-the-badge)
![Mods](https://img.shields.io/badge/Mods-97%20%2B%202%20Shaders-A855F7?style=for-the-badge)
![Quests](https://img.shields.io/badge/Quests-96%20(7%20Chapters)-F59E0B?style=for-the-badge)

**Gradual Tech Survival** — поэтапная техно-выживальческая сборка для кооперативной игры, объединяющая суровый (но без лишней духоты) старт в духе *Better Than Wolves* с единой индустриальной и приключенческой лестницей **Primity → Create → Oritech + Powah! → Mekanism → Пост-Дракон (Stellarity + Enderite + The Undergarden)**.

Убийство Дракона Края здесь — **не финал, а врата в Эпоху 5**: за честную последовательность отвечают **5 стадий хардлоков Chapters 2.6**, **единый датапак унификации и склейки рецептов** и **96 подробных квестов Theseus Quests** с точными крафтами прямо в описаниях.

---

## 🗺️ Дорожная карта прогрессии

```mermaid
flowchart LR
    E0["🪨 Эпоха 0: Primity<br/>Кремень • Костёр • Чугун<br/>(Create 100% закрыт)"]
    E1["⚙️ Эпоха 1: Андезит<br/>Доменная печь • Алмазы<br/>Базовый Create (616 предм.)"]
    E2["🔥 Эпоха 2: Незер и Пар<br/>Сполохи • Латунь • Поезда<br/>Точные механизмы • Незерит"]
    E3["🏭 Эпоха 3: Заводы<br/>Oritech • Единая Сталь<br/>Нефть • Лазер • Powah!"]
    E4["☢️ Эпоха 4: Хай-Тек и Дракон<br/>Mekanism ×5 • QIO • Реакторы<br/>12 Глаз • Дракон Stellarity"]
    E5["🌌 Эпоха 5: Пост-Дракон<br/>Stellarity (23 биома + Босс)<br/>Эндерит • Чёрная дыра • The Undergarden"]

    E0 -->|"16 слитков железа<br/>(era_1)"| E1
    E1 -->|"10 обсидиана + огниво<br/>(era_2)"| E2
    E2 -->|"4 Точных мех. + 8 Латун. корп.<br/>(era_3)"| E3
    E3 -->|"4 Мотора + 4 Core 3 + 4 Powah<br/>(era_4)"| E4
    E4 -->|"Энд + 4 Дыхания Дракона<br/>(era_5)"| E5
```

---

## ✨ Ключевые особенности

- **🔒 Настоящие хардлоки (Chapters 2.6):** заблокированные предметы скрыты в JEI, не подбираются с земли, выбрасываются из инвентаря и не крафтятся. Весь **Create (685 предметов)** полностью скрыт на Эпохе 0, а разблокировка идёт автоматически на всю команду по ключевым квестам.
- **🔗 Склейка рецептов и ноль дублей металлов:**
  - Вся сталь объединена в единый слиток (`oritech:steel_ingot`), дешёвый крафт стали в верстаке отключён.
  - Бронза единственная (`mekanism:ingot_bronze`).
  - Моторы и ядра **Oritech** + корпуса **Powah!** требуют **Точные механизмы** и **Латунные корпуса Create** + чугун **Primity**.
  - **Металлургический наполнитель** и **Стальной корпус Mekanism** требуют **Моторы Oritech**, **Machine Core 3** и **Dielectric Casing Powah!**.
  - **Катализатор портала в The Undergarden (`undergarden:catalyst`)** переписан на эндгейм-рецепт: **Слиток Эндерита** + **4 Atomic Alloy (Mekanism)** + **4 Fluxite (Oritech)**!
- **🌌 Пост-драконий эндгейм (Эпоха 5):** переработанный Энд (**Stellarity** — 23 биома, Алтарь Проклятых, Города Энда с испытаниями, босс *Empress of Light*), руда **Эндерит** (**Enderite Mod**), платина Энда + **Ускоритель частиц / Чёрная дыра Oritech** и целое новое подземное измерение **The Undergarden** (15 биомов, 4 руды и босс *Forgotten Guardian*).
- **📖 96 подробных квестов (7 глав, Theseus Quests):** ведут за руку от первых палок из листвы и розжига костра 4 палками до термоядерного реактора, Эндерита и Забытого Стража. 👉 [Интерактивная карта 96 квестов (GitHub Pages)](https://wurfilaxdd.github.io/gradual-tech-survival-26.1.2/).
- **🏕️ Умеренный хардкор без раздражающей рутины:**
  - Ванильное здоровье, **без порчи еды**, **без Waystones** (чтобы строить железные дороги и поезда Create), **без новых и элитных мобов**.
  - Сезоны (**Ecliptic Seasons**), температура и очистка воды (**Homeostatic**), костры (**Realistic Campfires** + лечение + защита от спавна), **Кровавые луны** (**Enhanced Celestials 2**), многоблочная кухня (**Cooking for Blockheads**), единый склад (**Tom's Simple Storage**), быстрая рубка деревьев (**FallingTree**).
- **🌍 Огромный мир и структуры:** **Terralith + Tectonic + Incendium + Stellarity + The Undergarden** + 8 структурных модов (*Dungeons & Taverns, Structory, Towns & Towers, Explorify, Moog's Structures, Villages & Pillages, Better Archeology*).
- **🤝 Кооп из коробки:** **Essential Mod** (игра с другом без аренды сервера) + **Lootr** (индивидуальный лут в сундуках для каждого игрока).
- **🚀 Оптимизация под 16 чанков + шейдеры:** **Sodium 0.9.2 + Iris 1.11.4 + Distant Horizons 3.4.1 + C2ME + ScalableLux + Chunky + Lithium + ModernFix + FerriteCore + BadOptimizations + More Culling** + 2 шейдерпака (*Complementary Reimagined* и *MakeUp Ultra Fast*).

---

## 📚 Документация репозитория

| Файл | Что внутри |
|---|---|
| [`PROGRESSION.md`](PROGRESSION.md) | Подробный разбор всех 5 эпох, переплавки `Primity`, склеек рецептов, хардлоков и 6 глав квестов |
| [`MODLIST.md`](MODLIST.md) | Полный категоризированный список всех **95 модов** и **2 шейдерпаков** со ссылками |
| [`FPS_AND_SHADERS.md`](FPS_AND_SHADERS.md) | Настройка памяти, ZGC, 16 чанков, Distant Horizons (96 LOD) и выбор шейдеров |
| [`CHANGELOG.md`](CHANGELOG.md) | История изменений сборки от `v1.0.0` до `v1.2.5` |
| [Интерактивная карта 82 квестов (GitHub Pages)](https://wurfilaxdd.github.io/gradual-tech-survival-26.1.2/) | Интерактивное дерево всех 82 квестов и таблица хардлоков (открывается в браузере офлайн) |

---

## 🛠️ Сборка и установка (Modrinth App)

### 1. Собрать `.mrpack` из исходников репозитория

Скрипт проверяет JSON/квесты и собирает готовый `dist/Gradual-Tech-Survival-26.1.2.mrpack`:

```bash
python scripts/validate_pack.py
python scripts/build_mrpack.py
```

> **Примечание о 3 портах CurseForge и ассетах Create:**  
> Из-за размера и лицензий бинарные `.jar` не хранятся в Git. Полный список и SHA-256 контрольные суммы перечислены в [`manifests/curseforge-manual.json`](manifests/curseforge-manual.json).  
> Если положить эти 4 файла в папку `vendor/` (или передать путь к установленному профилю флагом `--profile`), скрипт проверит их SHA-256 и сразу вошьёт их в `.mrpack` (формат «всё-в-одном» для друга):
> ```bash
> python scripts/build_mrpack.py --profile "C:\Users\<USER>\AppData\Roaming\ModrinthApp\profiles\Gradual-Tech-Survival-26.1.2"
> ```

### 2. Импорт и рекомендуемые настройки запуска

1. В **Modrinth App** нажми **«+» → Import from file** и выбери `Gradual-Tech-Survival-26.1.2.mrpack`.
2. Если собирал без `--profile`, докинь 3 порта CurseForge в `mods/` и `create-1.21.1-6.0.10.jar` в `config/create-adapted/external-assets/` (ссылки в [`manifests/curseforge-manual.json`](manifests/curseforge-manual.json)).
3. В настройках профиля Modrinth App выставь:
   - **Память (RAM):** `6144–8000 MB`
   - **Java arguments:** `-XX:+UseZGC` *(Java 25 поддерживает Generational ZGC без фризов сборки мусора)*
4. В настройках графики в игре:
   - **Render Distance:** `16` чанков
   - **Simulation Distance:** `8` чанков
   - **Distant Horizons:** уже преднастроен в [`config/DistantHorizons.toml`](config/DistantHorizons.toml) (`96` чанков LOD, `2` потока, `priority = 2` — чтобы ближние чанки через C2ME грузились в приоритете).

---

## 📂 Структура репозитория

```text
├── README.md                              # Обзор, дорожная карта и установка
├── PROGRESSION.md                         # Механики переплавки, склейки, хардлоки и квесты
├── MODLIST.md                             # Каталог всех 95 модов и 2 шейдеров
├── FPS_AND_SHADERS.md                     # Гайд по производительности и настройкам
├── CHANGELOG.md                           # Журнал изменений
├── pack.json                              # Паспорт сборки и версии загрузчика
├── manifests/
│   ├── mods-modrinth.json                 # 92 мода Modrinth (URL, SHA-1, SHA-512)
│   ├── shaders-modrinth.json              # 2 шейдерпака Modrinth
│   └── curseforge-manual.json             # 3 порта CurseForge + Create 6.0.10 assets (SHA-256)
├── datapacks/gradual-tech-progression/    # Исходник датапака (pack_format 101)
├── quests/theseus/                        # 82 квеста (6 глав) + конфиги Theseus Quests
├── config/                                # Преднастроенные конфиги (DistantHorizons, Paxi)
├── docs/quests_preview.html               # Интерактивное превью книги квестов
├── scripts/
│   ├── validate_pack.py                   # Валидатор JSON, квестов и непересечения стадий
│   └── build_mrpack.py                    # Сборщик .mrpack с проверкой SHA-256 и ZIP
└── .github/workflows/validate.yml         # CI-проверка при каждом пуше / PR
```
