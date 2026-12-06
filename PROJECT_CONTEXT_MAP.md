# 🗺️ PROJECT_CONTEXT_MAP — Быстрая карта проекта и автоматизации

> Сжатый справочник для быстрого поиска скриптов, аккаунтов, папок с видео, скиллов и команд.

---

## ⚙️ Среда и репозиторий

- **Рабочая папка:** `D:\APP BOTS WEBSITES DEVELOPMENT\test antigravity`
- **Python:** `C:\Users\humun\AppData\Local\Python\pythoncore-3.14-64\python.exe`
- **GitHub:** `https://github.com/smkbdh/decentraland-clipping-generator.git` (ветка `master`)
- **Глобальное правило (`RULE[user_global]`):** всегда коммитить и пушить изменения в GitHub (`origin/master`).
- **Рабочий стол Windows (OneDrive):** `C:\Users\humun\OneDrive\Desktop`

---

## 🔐 Подключённые аккаунты и профили

| Площадка | Аккаунт | Где хранится сессия / API | Назначение |
|---|---|---|---|
| **YouTube** | `AI Buddah \| заработок на нейросетях с 0 \| от А до Я` (`UCddDPV32r3iTlqGxgyTv3vA`) | Supabase ScatterSpark (`https://gsdgbuscghdygyptxthg.supabase.co`), таблица `connected_platforms` | Основной AI-канал (Shorts + обложки через Data API v3) |
| **Instagram** | `@om_ai_digital` | `instagram_browser_profile_ai/` (Playwright) | AI-направление, Reels |
| **Instagram** | `@kira.gyal` | `instagram_browser_profile/`, `instagram_browser_profile_kiraa/` | Музыка / COD кампании |
| **TikTok** | `@buddah_ai` | `tiktok_browser_profile/` (Playwright) | AI-ролики и клиппинг |
| **Content Rewards** | `digitalbuddah` | `rewards_browser_profile/` (Playwright) | Сабмит клипов на монетизацию |

- **Проверка всех AI-сессий одной командой:**  
  `& "C:\Users\humun\AppData\Local\Python\pythoncore-3.14-64\python.exe" check_all_connected_accounts.py`
- **Ручной вход в Instagram (`@om_ai_digital`) при запросе 2FA:**  
  Ярлык `Войти_в_Instagram.bat` (на Рабочем столе и в корне проекта).

---

## 🚀 Главные скрипты публикации

| Скрипт | Что делает |
|---|---|
| [`publish_minidocs.py`](file:///d:/APP%20BOTS%20WEBSITES%20DEVELOPMENT/test%20antigravity/publish_minidocs.py) | Пакетная публикация 10 мини-доков в YouTube Shorts (+ PNG-обложки через `thumbnails/set`) и TikTok (`@buddah_ai`) с интервалом 10 минут |
| [`publish_single_prophecy.py`](file:///d:/APP%20BOTS%20WEBSITES%20DEVELOPMENT/test%20antigravity/publish_single_prophecy.py) | Одиночная публикация ролика сразу на YouTube Shorts (+ JPG-обложка), Instagram Reels (`@om_ai_digital`) и TikTok (`@buddah_ai`) |
| [`D:\Buddah\reels_buddah\UPLOAD\publish_buddah.py`](file:///D:/Buddah/reels_buddah/UPLOAD/publish_buddah.py) | Пакетный публикатор по `manifest.json` на YT + IG (`@om_ai_digital`) + TT (`@buddah_ai`) с интервалом 2 ч; отчёт в `D:\Buddah\reels_buddah\UPLOAD\отчёт.md` |
| [`auto_pipeline.py`](file:///d:/APP%20BOTS%20WEBSITES%20DEVELOPMENT/test%20antigravity/auto_pipeline.py) | Базовый модуль загрузки в Supabase Storage + Edge Function `youtube-upload` *(напрямую не запускать — зашиты старые теги)* |
| [`instagram_uploader.py`](file:///d:/APP%20BOTS%20WEBSITES%20DEVELOPMENT/test%20antigravity/instagram_uploader.py) | Базовый Playwright-загрузчик Instagram *(использовать как библиотеку с переопределением `PROFILE_DIR` и `update_markdown`)* |
| [`tiktok_uploader.py`](file:///d:/APP%20BOTS%20WEBSITES%20DEVELOPMENT/test%20antigravity/tiktok_uploader.py) | Базовый Playwright-загрузчик TikTok Studio (`@buddah_ai`) |
| [`content_rewards_submitter.py`](file:///d:/APP%20BOTS%20WEBSITES%20DEVELOPMENT/test%20antigravity/content_rewards_submitter.py) | Авто-сабмит ссылок на `contentrewards.com` |
| [`check_content_rewards_submissions.py`](file:///d:/APP%20BOTS%20WEBSITES%20DEVELOPMENT/test%20antigravity/check_content_rewards_submissions.py) | Скриншот и проверка статусов сабмитов на Content Rewards |

> **Ограничение YouTube API:** поле «Связанное видео» (Related video) для Shorts через публичный API Google недоступно — выставляется вручную в YouTube Studio.

---

## 📁 Где лежат материалы и проекты

- **Актуальный пак 17 рилсов (Выпуски 1–2):** `D:\Buddah\reels_buddah\UPLOAD\` (`videos/`, `texts/`, `manifest.json`, `отчёт.md`, `ИНСТРУКЦИЯ_ДЛЯ_АГЕНТА.md`)
- **Старые рилсы (не использовать):** `D:\Buddah\reels_episode_01\`
- **Бэкенд и фронт автопостинга (ScatterSpark):** `D:\APP BOTS WEBSITES DEVELOPMENT\scatter-spark\` (`youtube-auth`, `youtube-upload`, `meta-auth`)
- **Remotion-проекты выпусков:** `projects\ai_boom_vibe_coding\`, `projects\geo_documentary_episode_02\`
- **Клиппинг (Ring Drone / Warzone / музыка):** `raw_clips\`, `ready_videos\`, `ready_music_videos\`, `mastered_releases\`
- **Отчёты по кампаниям в корне:** `PUBLISHING_SYSTEM_GUIDE.md`, `PUBLISHED_RING_DRONE_LINKS.md`, `PUBLISHED_WARZONE_TIKTOK_LINKS.md`, `PUBLISHED_YOUTUBE_MUSIC_SHORTS.md`

---

## 🧠 Скиллы (`.agent/skills/` и `C:\Users\humun\.gemini\skills\`)

- **Продакшн AI Будды:** `buddah-video-production`, `buddah-character-director`, `aibuddah-realism-director`, `motion-graphics-3d`, `sound-beat-sync`, `speech-qa-verification`, `video-assembly-automation`, `remotion-youtube-production`
- **Медиа и футажи:**
  - `media-use` (HyperFrames: HeyGen 75k+ ассетов, Openverse SFX, генерация)
  - `add-b-roll-over-dialogue` (Kino: B-roll под речь)
  - `youtube-research` (Kino: поиск и скачивание с YouTube)
  - `fal-media-generation` (Kino: генерация через `fal`)
  - **Стоковые API (Pexels / Pixabay / Unsplash):** отдельный скилл ещё не создан, ключи в `.env` пока не добавлены.

---

## ✅ Статус последних серий публикаций

- **17 рилсов AI Будды (YT + IG `@om_ai_digital` + TT `@buddah_ai`):** 51/51 опубликовано без ошибок (`D:\Buddah\reels_buddah\UPLOAD\отчёт.md`)
- **10 мини-доков `BuddahAI_10_MiniDocs_2min` (YT + обложки + TT `@buddah_ai`):** 10/10 опубликовано
- **`BuddahAI_Prophecy_V6.mp4` (YT + обложка + IG `@om_ai_digital` + TT `@buddah_ai`):** опубликовано
- **Клиппинг Content Rewards:** Ring Drone (6/6 TikTok), Warzone (5/5 TikTok)
