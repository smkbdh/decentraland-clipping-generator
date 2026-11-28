# -*- coding: utf-8 -*-
"""Публикация ролика BuddahAI_Prophecy_V6.mp4 на YouTube Shorts, Instagram Reels (@om_ai_digital) и TikTok (@buddah_ai)."""
import re
import sys
import time
from pathlib import Path
import requests

sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = Path(__file__).resolve().parent
VIDEO_PATH = Path(r"C:\Users\humun\.gemini\antigravity\brain\6c34c86a-df7c-453b-80e4-19ab331d7d1d\.user_uploaded\media_1795886382956_f5653f3d.mp4")
COVER_PATH = Path(r"C:\Users\humun\.gemini\antigravity\brain\6c34c86a-df7c-453b-80e4-19ab331d7d1d\.user_uploaded\media_1795886392801_e7002b84.jpg")

TITLE = "Ты сам создаёшь страх? Самосбывающееся пророчество"
BODY = (
    "А что, если твои убеждения незаметно управляют твоими поступками, "
    "а поступки создают реальность, которая подтверждает эти убеждения?\n\n"
    "Какой твой страх уже становился реальностью из-за того, что ты сам действовал под его влиянием?\n\n"
    "Хочешь научиться создавать такие ролики с помощью ИИ? Пиши «АГЕНТ» в комментариях."
)
HASHTAGS = "#BuddahAI #ИИагенты #Нейросети #ИскусственныйИнтеллект #Автоматизация #AIVideo"
YT_TAGS = ["BuddahAI", "ИИагенты", "Нейросети", "ИскусственныйИнтеллект", "Автоматизация", "AIVideo", "shorts"]


def publish_youtube():
    import auto_pipeline as ap
    description = f"{BODY}\n\n{HASHTAGS} #shorts"
    token, uid = ap.get_valid_session()
    h = {"apikey": ap.ANON_KEY, "Authorization": f"Bearer {token}"}
    storage_path = f"{uid}/{int(time.time())}_BuddahAI_Prophecy_V6.mp4"
    print("[YT] Загружаем видео в Supabase Storage...", flush=True)
    with open(VIDEO_PATH, "rb") as f:
        res = requests.post(
            f"{ap.SUPABASE_URL}/storage/v1/object/videos/{storage_path}",
            headers={**h, "Content-Type": "video/mp4"},
            data=f.read(),
            timeout=180,
        )
    if res.status_code not in (200, 201):
        raise RuntimeError(f"storage {res.status_code}: {res.text[:200]}")

    jh = {**h, "Content-Type": "application/json", "Prefer": "return=representation"}
    vr = requests.post(
        f"{ap.SUPABASE_URL}/rest/v1/videos",
        headers=jh,
        json={"user_id": uid, "file_name": "BuddahAI_Prophecy_V6.mp4", "file_path": storage_path, "file_size": VIDEO_PATH.stat().st_size, "status": "uploaded"},
        timeout=30,
    )
    post_id = None
    if vr.status_code in (200, 201) and vr.json():
        pr = requests.post(
            f"{ap.SUPABASE_URL}/rest/v1/posts",
            headers=jh,
            json={"user_id": uid, "video_id": vr.json()[0]["id"], "title": TITLE, "description": description, "status": "pending"},
            timeout=30,
        )
        if pr.status_code in (200, 201) and pr.json():
            post_id = pr.json()[0]["id"]

    print("[YT] Запускаем youtube-upload...", flush=True)
    er = requests.post(
        f"{ap.SUPABASE_URL}/functions/v1/youtube-upload",
        headers=jh,
        timeout=300,
        json={
            "user_id": uid,
            "video_path": storage_path,
            "title": TITLE,
            "description": description,
            "tags": YT_TAGS,
            "is_shorts": True,
            "privacy_status": "public",
            "post_id": post_id,
        },
    )
    if er.status_code != 200:
        raise RuntimeError(f"youtube-upload {er.status_code}: {er.text[:200]}")

    yt_url = er.json().get("url", "")
    cover_note = "пропущена"
    m = re.search(r"(?:shorts/|v=)([A-Za-z0-9_-]{11})", yt_url)
    if m and COVER_PATH.exists():
        r_cp = requests.get(
            f"{ap.SUPABASE_URL}/rest/v1/connected_platforms?user_id=eq.{uid}&platform=eq.youtube&select=access_token",
            headers=h, timeout=15,
        )
        if r_cp.status_code == 200 and r_cp.json():
            yt_token = r_cp.json()[0].get("access_token")
            if yt_token:
                r_thumb = requests.post(
                    f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={m.group(1)}&uploadType=media",
                    headers={"Authorization": f"Bearer {yt_token}", "Content-Type": "image/jpeg"},
                    data=COVER_PATH.read_bytes(),
                    timeout=60,
                )
                cover_note = "установлена" if r_thumb.status_code in (200, 201) else f"API {r_thumb.status_code}"
    print(f"[YT] ГОТОВО: {yt_url} | Обложка: {cover_note}", flush=True)
    return yt_url, cover_note


def publish_instagram():
    from playwright.sync_api import sync_playwright
    import instagram_uploader as ig
    ig.PROFILE_DIR = BASE_DIR / "instagram_browser_profile_ai"
    ig.PUBLISHED_REELS = {}
    ig.update_markdown = lambda: None
    caption = f"{BODY}\n\n{HASHTAGS}"
    item = {"index": 1, "name": "BuddahAI_Prophecy_V6", "file": VIDEO_PATH, "caption": caption}
    with sync_playwright() as p:
        ctx = ig.launch_browser(p, headless=True)
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        ig.check_and_wait_for_login(page)
        ok = ig.upload_reel(page, item)
        url = ig.PUBLISHED_REELS.get(1)
        time.sleep(5)
        ctx.close()
    if not ok:
        raise RuntimeError("Instagram upload failed")
    print(f"[IG] ГОТОВО: {url}", flush=True)
    return url or "опубликовано (@om_ai_digital)"


def publish_tiktok():
    from playwright.sync_api import sync_playwright
    import tiktok_uploader as tt
    caption = f"{TITLE}\n\n{BODY}\n\n{HASHTAGS}"
    item = {"index": 1, "name": "BuddahAI_Prophecy_V6", "file": VIDEO_PATH, "caption": caption}
    with sync_playwright() as p:
        ctx = tt.launch_browser(p, headless=True)
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        tt.check_and_wait_for_login(page)
        ok = tt.upload_single_video(page, item)
        time.sleep(5)
        ctx.close()
    if not ok:
        raise RuntimeError("TikTok upload failed")
    print("[TT] ГОТОВО: опубликовано (@buddah_ai)", flush=True)
    return "опубликовано (@buddah_ai)"


def main():
    results = {}
    for name, fn in [("YouTube Shorts", publish_youtube), ("Instagram Reels", publish_instagram), ("TikTok", publish_tiktok)]:
        try:
            results[name] = fn()
        except Exception as e:
            print(f"[{name}] ОШИБКА: {e}", flush=True)
            results[name] = f"ОШИБКА: {e}"
    print("\n=== ИТОГ ===", flush=True)
    for k, v in results.items():
        print(f"{k}: {v}", flush=True)


if __name__ == "__main__":
    main()
