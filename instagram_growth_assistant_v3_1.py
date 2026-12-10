# -*- coding: utf-8 -*-
"""
Instagram Growth Assistant - Hamin Edition 3.1
Android / Termux | Semi-automatic | Standard library only

Run:
    python instagram_growth_assistant_v3.py

The app prepares content drafts and stores them locally.
Publishing remains manual: review the draft, then publish it yourself in Instagram.
"""

import csv
import random
import re
from pathlib import Path
from datetime import date, datetime, timedelta

APP_DIR = Path(__file__).resolve().parent
DATA_DIR = APP_DIR / "hamin_instagram_data"
DRAFTS_DIR = DATA_DIR / "drafts"
DATA_DIR.mkdir(exist_ok=True)
DRAFTS_DIR.mkdir(exist_ok=True)

FOLLOWERS_FILE = DATA_DIR / "followers.csv"
PLAN_FILE = DATA_DIR / "content_plan.csv"
POSTS_FILE = DATA_DIR / "post_performance.csv"

WEEKDAYS = ["شنبه", "یکشنبه", "دوشنبه", "سه‌شنبه", "چهارشنبه", "پنجشنبه", "جمعه"]

TOPICS = {
    "خورشیدی": [
        "نیروگاه خورشیدی چگونه برق تولید می‌کند؟",
        "تفاوت سامانه خورشیدی متصل به شبکه و هیبرید",
        "نقش اینورتر در نیروگاه خورشیدی",
        "تفاوت و کاربرد تابلوهای AC و DC",
        "اهمیت کابل‌کشی اصولی در سامانه خورشیدی",
        "ارتینگ و حفاظت الکتریکی در نیروگاه خورشیدی",
        "مراحل نصب سازه و پنل خورشیدی",
        "نکات مهم پیش از راه‌اندازی نیروگاه خورشیدی",
        "نگهداری و پایش عملکرد پنل‌های خورشیدی",
        "عوامل مؤثر بر تولید واقعی انرژی پنل‌ها",
        "آشنایی با تجهیزات حفاظتی سمت DC",
        "چک‌لیست بازدید فنی نیروگاه خورشیدی",
    ],
    "صنعتی": [
        "معرفی اجزای تابلو برق صنعتی",
        "تفاوت تجهیزات حفاظتی در مدارهای صنعتی",
        "نقش نقشه‌خوانی در اجرای تأسیسات",
        "اصول ایمنی هنگام کار با تابلو برق",
        "نگهداری پیشگیرانه تجهیزات صنعتی",
        "ابزارهای ضروری تکنسین نصب و اجرا",
        "از طراحی تا راه‌اندازی یک پروژه صنعتی",
        "اهمیت انتخاب کابل و سطح مقطع مناسب",
        "عیب‌یابی اصولی تجهیزات الکتریکی",
        "هماهنگی تیم برق و مکانیک در پروژه‌ها",
    ],
    "پروژه": [
        "گزارش تصویری از مراحل اجرای پروژه",
        "معرفی یک چالش اجرایی و راه‌حل آن",
        "پیشرفت عملیات نصب تجهیزات",
        "معرفی تجهیزات به‌کاررفته در پروژه",
        "کنترل کیفیت و بازبینی پیش از تحویل",
        "پشت صحنه فعالیت تیم فنی",
    ],
}

CAPTION_OPENERS = {
    "خورشیدی": [
        "تولید انرژی پاک فقط به نصب پنل محدود نمی‌شود؛ طراحی، حفاظت و اجرای صحیح هم اهمیت دارند. ☀️",
        "عملکرد مطمئن یک سامانه خورشیدی از انتخاب درست تجهیزات و اجرای اصولی آغاز می‌شود. ⚡",
        "در نیروگاه خورشیدی، هر جزء از پنل تا اینورتر و تابلوهای حفاظتی نقش مشخصی دارد.",
    ],
    "صنعتی": [
        "در پروژه‌های صنعتی، دقت در جزئیات فنی تفاوت بزرگی ایجاد می‌کند. ⚙️",
        "اجرای استاندارد، ایمنی و شناخت تجهیزات سه اصل مهم در فعالیت‌های صنعتی هستند.",
        "راهکار مهندسی زمانی ارزشمند است که در اجرا قابل اتکا باشد.",
    ],
    "پروژه": [
        "در هر پروژه، برنامه‌ریزی و اجرای دقیق در کنار کنترل کیفیت اهمیت دارد.",
        "نگاهی به بخشی از فعالیت‌های اجرایی و فنی تیم هامین الکترونیک.",
        "از آماده‌سازی تا اجرا؛ جزئیات هر مرحله در نتیجه نهایی اثرگذارند.",
    ],
}

HASHTAGS = {
    "خورشیدی": [
        "#هامین_الکترونیک", "#انرژی_خورشیدی", "#نیروگاه_خورشیدی",
        "#پنل_خورشیدی", "#اینورتر", "#انرژی_پاک", "#برق_خورشیدی",
        "#SolarEnergy", "#SolarPV", "#SolarPower", "#RenewableEnergy",
        "#Photovoltaic", "#CleanEnergy",
    ],
    "صنعتی": [
        "#هامین_الکترونیک", "#مهندسی", "#برق_صنعتی",
        "#تجهیزات_صنعتی", "#تابلو_برق", "#تاسیسات_صنعتی",
        "#IndustrialEngineering", "#ElectricalEngineering",
        "#Engineering", "#Industry", "#Maintenance",
    ],
    "پروژه": [
        "#هامین_الکترونیک", "#پروژه_اجرایی", "#نصب_و_راه_اندازی",
        "#مهندسی", "#انرژی", "#صنعت", "#Engineering",
        "#ProjectExecution", "#SolarProject", "#TechnicalTeam",
    ],
}

FORMATS = ["ریلز", "پست اسلایدی", "استوری"]
STATUSES = ["پیش‌نویس", "نیازمند بررسی", "تأییدشده", "منتشرشده"]


def pause():
    input("\nبرای ادامه Enter را بزنید...")


def ask_choice(prompt, options):
    print("\n" + prompt)
    for i, option in enumerate(options, 1):
        print(f"{i}. {option}")
    while True:
        value = input("انتخاب: ").strip()
        if value.isdigit() and 1 <= int(value) <= len(options):
            return options[int(value) - 1]
        print("شماره انتخاب معتبر نیست.")


def ask_text(prompt, default=""):
    value = input(prompt).strip()
    return value if value else default


def safe_filename(value):
    value = re.sub(r"[^\w\-]+", "_", value, flags=re.UNICODE).strip("_")
    return value[:45] or "content"


def make_caption(category, topic, audience, call_to_action, extra):
    opener = random.choice(CAPTION_OPENERS[category])
    lines = [opener, "", f"موضوع: {topic}"]
    if extra:
        lines += ["", extra]
    if audience:
        lines += ["", f"این محتوا برای علاقه‌مندان و فعالان حوزه {audience} تهیه شده است."]
    if call_to_action:
        lines += ["", call_to_action]
    lines += ["", "هامین الکترونیک | مهندسی، اجرا و تجهیزات صنعتی و انرژی"]
    return "\n".join(lines)


def make_reel_script(topic):
    return (
        "سناریوی پیشنهادی ریلز (حدود ۲۰ تا ۳۵ ثانیه)\n"
        "۱) شروع / قلاب (۳ ثانیه): یک سؤال یا نکته جذاب درباره موضوع مطرح کنید.\n"
        f"۲) بخش اصلی (۱۵ تا ۲۵ ثانیه): موضوع «{topic}» را با تصاویر واقعی و توضیح کوتاه نشان دهید.\n"
        "۳) جمع‌بندی (۵ ثانیه): مهم‌ترین نکته فنی را بیان کنید.\n"
        "۴) دعوت به تعامل: از مخاطب بخواهید سؤال خود را در کامنت بنویسد.\n"
        "\nنکته: از نمایش اطلاعات محرمانه پروژه، چهره افراد بدون اجازه، "
        "شماره سریال تجهیزات و جزئیات ایمنی حساس خودداری کنید."
    )


def save_draft(category, content_format, topic, caption, hashtags, reel_script):
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    filename = f"{stamp}_{safe_filename(topic)}.md"
    path = DRAFTS_DIR / filename
    content = [
        "# پیش‌نویس محتوای اینستاگرام - هامین الکترونیک",
        f"- تاریخ ایجاد: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"- دسته: {category}",
        f"- قالب: {content_format}",
        f"- وضعیت: {STATUSES[0]}",
        "",
        "## موضوع",
        topic,
        "",
        "## کپشن پیشنهادی",
        caption,
        "",
        "## هشتگ‌ها",
        " ".join(hashtags),
        "",
    ]
    if reel_script:
        content += ["## سناریوی ریلز", reel_script, ""]
    content += [
        "## بررسی پیش از انتشار",
        "- [ ] صحت فنی اطلاعات بررسی شد",
        "- [ ] تصاویر و ویدئوها مجوز انتشار دارند",
        "- [ ] اطلاعات محرمانه یا حساس حذف شده است",
        "- [ ] متن و نگارش بازبینی شد",
        "- [ ] انتشار نهایی توسط مدیر صفحه تأیید شد",
    ]
    path.write_text("\n".join(content), encoding="utf-8")
    return path


def create_content_package():
    category = ask_choice("دسته محتوا را انتخاب کنید:", list(TOPICS.keys()))
    topic = ask_choice("موضوع را انتخاب کنید:", TOPICS[category])
    content_format = ask_choice("قالب انتشار:", FORMATS)
    audience = ask_text("مخاطب هدف (مثلاً کارفرمایان، تکنسین‌ها، مهندسان) [اختیاری]: ")
    extra = ask_text("نکته یا توضیح اختصاصی که باید در کپشن بیاید [اختیاری]: ")
    cta = ask_text(
        "دعوت به اقدام [پیش‌فرض: اگر پرسشی دارید در دیدگاه‌ها مطرح کنید]: ",
        "اگر پرسشی دارید در دیدگاه‌ها مطرح کنید."
    )

    caption = make_caption(category, topic, audience, cta, extra)
    tags = random.sample(HASHTAGS[category], min(8, len(HASHTAGS[category])))
    reel_script = make_reel_script(topic) if content_format == "ریلز" else ""

    print("\n" + "=" * 48)
    print("پیش‌نمایش بسته محتوایی")
    print("=" * 48)
    print("\nکپشن:\n" + caption)
    print("\nهشتگ‌ها:\n" + " ".join(tags))
    if reel_script:
        print("\n" + reel_script)

    save = ask_choice("پیش‌نویس ذخیره شود؟", ["بله", "خیر"])
    if save == "بله":
        path = save_draft(category, content_format, topic, caption, tags, reel_script)
        print(f"\nپیش‌نویس ذخیره شد:\n{path}")
        print("برای انتشار، فایل را بازبینی و سپس به‌صورت دستی در اینستاگرام منتشر کنید.")


def show_ideas():
    print("\n--- بانک ایده‌های محتوا ---")
    for category, topics in TOPICS.items():
        print(f"\n[{category}]")
        for index, topic in enumerate(topics, 1):
            print(f"{index}. {topic}")


def create_weekly_plan():
    start = date.today()
    # شروع برنامه از شنبه جاری
    start -= timedelta(days=(start.weekday() + 2) % 7)
    rows = []
    print("\n--- برنامه پیشنهادی هفتگی ---")
    for i, weekday in enumerate(WEEKDAYS):
        category = random.choice(list(TOPICS.keys()))
        topic = random.choice(TOPICS[category])
        content_format = FORMATS[i % len(FORMATS)]
        plan_date = start + timedelta(days=i)
        row = {
            "date": plan_date.isoformat(),
            "weekday": weekday,
            "category": category,
            "format": content_format,
            "topic": topic,
            "status": "برنامه‌ریزی‌شده",
        }
        rows.append(row)
        print(f"{weekday} | {plan_date.isoformat()} | {content_format} | {topic}")

    if ask_choice("برنامه ذخیره شود؟", ["بله", "خیر"]) == "بله":
        exists = PLAN_FILE.exists()
        with PLAN_FILE.open("a", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
            if not exists:
                writer.writeheader()
            writer.writerows(rows)
        print(f"ذخیره شد: {PLAN_FILE}")


def show_drafts():
    files = sorted(DRAFTS_DIR.glob("*.md"), reverse=True)
    if not files:
        print("هنوز پیش‌نویسی ذخیره نشده است.")
        return
    print("\n--- پیش‌نویس‌های ذخیره‌شده ---")
    for i, path in enumerate(files, 1):
        print(f"{i}. {path.name}")
    print(f"\nمسیر پوشه برای باز کردن در گوشی:\n{DRAFTS_DIR}")


def read_csv(path):
    if not path.exists():
        return []
    with path.open("r", newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def write_csv(path, fieldnames, rows):
    with path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def record_followers():
    while True:
        raw = input("تعداد دنبال‌کنندگان فعلی: ").strip()
        try:
            count = int(raw)
            if count < 0:
                raise ValueError
            break
        except ValueError:
            print("یک عدد صحیح و غیرمنفی وارد کنید.")

    today = date.today().isoformat()
    rows = read_csv(FOLLOWERS_FILE)
    found = False
    for row in rows:
        if row.get("date") == today:
            row["followers"] = str(count)
            found = True
    if not found:
        rows.append({"date": today, "followers": str(count)})
    rows.sort(key=lambda r: r["date"])
    write_csv(FOLLOWERS_FILE, ["date", "followers"], rows)
    print("آمار دنبال‌کنندگان ذخیره شد.")


def growth_report():
    rows = read_csv(FOLLOWERS_FILE)
    valid = []
    for row in rows:
        try:
            valid.append((row["date"], int(row["followers"])))
        except (KeyError, ValueError):
            continue
    valid.sort()
    if len(valid) < 2:
        print("برای گزارش رشد، آمار حداقل دو تاریخ متفاوت را ثبت کنید.")
        return
    first_date, first = valid[0]
    last_date, last = valid[-1]
    change = last - first
    print("\n--- گزارش رشد دنبال‌کنندگان ---")
    print(f"اولین ثبت: {first_date} | {first:,}")
    print(f"آخرین ثبت: {last_date} | {last:,}")
    print(f"تغییر خالص: {change:+,}")
    if first:
        print(f"درصد تغییر: {(change / first) * 100:.2f}%")


def record_post_performance():
    print("\nآمار یک پست منتشرشده را وارد کنید.")
    post_date = ask_text("تاریخ انتشار (YYYY-MM-DD) [امروز]: ", date.today().isoformat())
    try:
        datetime.strptime(post_date, "%Y-%m-%d")
    except ValueError:
        print("فرمت تاریخ معتبر نیست. نمونه صحیح: 2026-12-11")
        return
    title = ask_text("عنوان یا موضوع پست: ", "بدون عنوان")
    values = {}
    for key, label in [
        ("reach", "دسترسی (Reach)"),
        ("likes", "پسند (Likes)"),
        ("comments", "دیدگاه (Comments)"),
        ("saves", "ذخیره (Saves)"),
        ("shares", "اشتراک‌گذاری (Shares)"),
    ]:
        while True:
            raw = input(f"{label}: ").strip()
            try:
                number = int(raw)
                if number < 0:
                    raise ValueError
                values[key] = number
                break
            except ValueError:
                print("عدد صحیح و غیرمنفی وارد کنید.")

    interactions = values["likes"] + values["comments"] + values["saves"] + values["shares"]
    engagement = (interactions / values["reach"] * 100) if values["reach"] else 0.0
    row = {
        "date": post_date,
        "title": title,
        **{key: str(value) for key, value in values.items()},
        "engagement_rate_percent": f"{engagement:.2f}",
    }
    rows = read_csv(POSTS_FILE)
    rows.append(row)
    write_csv(
        POSTS_FILE,
        ["date", "title", "reach", "likes", "comments", "saves", "shares", "engagement_rate_percent"],
        rows,
    )
    print(f"آمار ذخیره شد. نرخ تعامل بر اساس دسترسی: {engagement:.2f}%")


def performance_report():
    rows = read_csv(POSTS_FILE)
    if not rows:
        print("هنوز آمار عملکرد پستی ثبت نشده است.")
        return
    print("\n--- گزارش عملکرد محتوا ---")
    for row in rows[-15:]:
        print(
            f"{row.get('date')} | {row.get('title')} | "
            f"Reach: {row.get('reach')} | تعامل: "
            f"{row.get('engagement_rate_percent')}%"
        )
    rates = []
    for row in rows:
        try:
            rates.append(float(row["engagement_rate_percent"]))
        except (KeyError, ValueError):
            pass
    if rates:
        print(f"\nمیانگین نرخ تعامل ثبت‌شده: {sum(rates) / len(rates):.2f}%")


def main():
    while True:
        print("\n" + "=" * 52)
        print(" INSTAGRAM GROWTH ASSISTANT | HAMIN EDITION 3.1")
        print("=" * 52)
        print("1. ساخت بسته محتوایی (کپشن + هشتگ + سناریو)")
        print("2. مشاهده بانک ایده‌ها")
        print("3. ساخت برنامه هفتگی")
        print("4. مشاهده پیش‌نویس‌های ذخیره‌شده")
        print("5. ثبت تعداد دنبال‌کنندگان")
        print("6. گزارش رشد دنبال‌کنندگان")
        print("7. ثبت آمار عملکرد پست")
        print("8. گزارش عملکرد محتوا")
        print("0. خروج")

        choice = input("\nانتخاب شما: ").strip()
        actions = {
            "1": create_content_package,
            "2": show_ideas,
            "3": create_weekly_plan,
            "4": show_drafts,
            "5": record_followers,
            "6": growth_report,
            "7": record_post_performance,
            "8": performance_report,
        }
        if choice == "0":
            print("برنامه بسته شد.")
            break
        action = actions.get(choice)
        if action:
            try:
                action()
            except (OSError, csv.Error) as error:
                print(f"خطا در ذخیره یا خواندن فایل: {error}")
            pause()
        else:
            print("گزینه نامعتبر است.")


if __name__ == "__main__":
    main()
