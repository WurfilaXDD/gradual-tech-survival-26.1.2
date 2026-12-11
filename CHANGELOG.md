# 📜 История изменений (Changelog)

## `v1.2.5` — Полная блокировка Create в Эпохе 0 и Git-репозиторий
- **Хардлоки (`Chapters 2.6`):** разделены все **685** зарегистрированных предметов `Create` строго без пересечений (`era_1`: 616 базовых/андезитовых/медных предметов; `era_2`: 69 продвинутых предметов — латунь, горелка сполоха, точные механизмы, паровой котёл, поезда). На Эпохе 0 теперь скрыт **100% Create**.
- **Исправление Незерита:** убран дубль `minecraft:netherite_*` из `era_1.json` (с учётом OR-семантики `Chapters 2.6` Незерит теперь гарантированно закрыт до Эпохи 2).
- **Медь:** оставлена доступной на Эпохе 0 как честная промежуточная броня и инструменты до выхода в железо.
- **Документация и CI:** оформлен Git-репозиторий с валидатором `scripts/validate_pack.py`, сборщиком `scripts/build_mrpack.py`, GitHub Actions CI и интерактивным превью `docs/quests_preview.html`.

## `v1.2.4` — Полная переработка книги квестов (82 квеста)
- Переписана книга **Theseus Quests**: вместо 26 общих квестов созданы **82 подробных квеста в 6 главах** с точными рецептами крафтов (топор 2×2, кирка 3×3, костёр и его розжиг 4 палками, очистка воды, чугун → железо, Create, Oritech, Powah!, Mekanism, 12 Глаз Энда).
- Добавлена отдельная глава **«Быт, Кухня, Склад и Путешествия»** (13 квестов).
- Исправлен ID в `era_2.json`: `create:train_casing` → `create:railway_casing`.

## `v1.2.3` — Быстрая рубка деревьев и фикс прогрузки чанков
- Добавлен **FallingTree** (`FallingTree-26.1.2-25.jar`, всего **95 модов**) для рубки деревьев целиком с честным расходом прочности (Shift = 1 блок).
- Настроен `config/DistantHorizons.toml` (`lodChunkRenderDistanceRadius = 96`, `numberOfThreads = 2`, `threadRunTimeRatio = "0.5"`, `threadPriority = 2`), чтобы DH не душил генерацию ближних чанков через C2ME.

## `v1.2.2` — Стабилизация запуска и проверка в мире
- Удалён `Alloyed` (конфликт `NoClassDefFoundError` с `Create: Adapted`), сталь сведена к `oritech:steel_ingot`.
- Добавлена недостающая зависимость `YUNG's API 6.1.3` для `Paxi`.
- Выровнен стек Sodium: `Sodium 0.9.2` + `Sodium Extra 0.9.5` + `Reese's Sodium Options 2.2.6` (совместимость с `Iris 1.11.4` и `Better Block Entities 1.3.7`).
- Исправлен баг импорта Modrinth App: всем модам выставлен `env.client = "required"`.

## `v1.2.0` — Настоящие хардлоки и склейка рецептов
- Подключён **Chapters 2.6** + глобальный датапак `gradual_tech_progression.zip` через **Paxi**.
- Убран **Applied Energistics 2** (заменён на **Tom's Simple Storage** + **Mekanism QIO**).
- Добавлены **Essential Mod**, **Lootr**, **Punchy!**, **Not Enough Animations**, **3D Skin Layers**, полный стек генерации структур без новых мобов и Кровавые луны.

## `v1.1.0` — Оптимизация под 16 чанков + шейдеры
- Добавлены **Iris Shaders**, **Distant Horizons**, **C2ME**, **ScalableLux**, **Chunky**, **ModernFix**, **BadOptimizations**, **More Culling**, **Better Block Entities** и 2 шейдерпака.

## `v1.0.0` — Первая база на NeoForge `26.1.2`
- Собрана связка **Create: Adapted + Oritech + Powah! + Mekanism** на Minecraft `26.1.2` / NeoForge `26.1.2.130`.
