
import csv
import json
import random
from pathlib import Path
from datetime import datetime, date

# Instagram Growth Assistant
# Focus: Industry, Engineering & Renewable Energy

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

IDEAS = [
    "How does a solar power plant work?",
    "On-grid vs Hybrid solar systems",
    "Inside an industrial electrical panel",
    "How much electricity can solar panels produce?",
    "A day at an industrial project",
    "Common mistakes in solar panel installation",
    "How does an inverter work?",
    "The future of renewable energy",
    "Industrial engineering in everyday life",
    "Solar panel cleaning and maintenance"
]

HASHTAGS = [
    "#SolarEnergy",
    "#RenewableEnergy",
    "#SolarPower",
    "#IndustrialEngineering",
    "#ElectricalEngineering",
    "#Engineering",
    "#CleanEnergy",
    "#SolarPanels",
    "#Technology",
    "#Sustainability"
]

CAPTIONS = {
    "fa": [
        "آینده انرژی، در دستان فناوری و نوآوری است. ☀️⚙️",
        "یک قدم دیگر به سوی آینده‌ای پایدارتر. 🌱",
        "مهندسی، صنعت و انرژی‌های تجدیدپذیر؛ ترکیب آینده. 🚀"
    ],
    "en": [
        "Building a smarter and more sustainable future. ☀️",
        "Engineering innovation meets renewable energy. ⚙️",
        "Powering the future with clean energy. 🌱"
    ]
}


def choose_idea():
    print("\n--- Reel Ideas ---")
    for i, idea in enumerate(IDEAS, 1):
        print(f"{i}. {idea}")


def generate_caption():
    language = input("Language (fa/en): ").strip().lower()

    if language not in CAPTIONS:
        language = "en"

    caption = random.choice(CAPTIONS[language])

    print("\n--- Suggested Caption ---")
    print(caption)


def generate_hashtags():
    selected = random.sample(HASHTAGS, 7)

    print("\n--- Suggested Hashtags ---")
    print(" ".join(selected))


def weekly_plan():
    print("\n--- Weekly Content Plan ---")

    days = [
        "Saturday", "Sunday", "Monday",
        "Tuesday", "Wednesday", "Thursday", "Friday"
    ]

    ideas = random.sample(IDEAS, 7)

    for day, idea in zip(days, ideas):
        print(f"{day}: {idea}")


def log_followers():
    file = DATA_DIR / "followers.csv"
    exists = file.exists()

    try:
        count = int(input("Current follower count: "))
        if count < 0:
            raise ValueError
    except ValueError:
        print("Please enter a valid number.")
        return

    with file.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        if not exists:
            writer.writerow(["date", "followers"])

        writer.writerow([date.today().isoformat(), count])

    print("Follower statistics saved successfully!")


def growth_report():
    file = DATA_DIR / "followers.csv"

    if not file.exists():
        print("No statistics recorded yet.")
        return

    with file.open("r", encoding="utf-8") as f:
        records = list(csv.DictReader(f))

    if len(records) < 2:
        print("Record follower statistics at least twice.")
        return

    first = int(records[0]["followers"])
    latest = int(records[-1]["followers"])

    growth = latest - first

    print("\n--- Growth Report ---")
    print(f"First recorded: {first}")
    print(f"Latest recorded: {latest}")
    print(f"Net growth: {growth:+d}")

    if first > 0:
        percentage = (growth / first) * 100
        print(f"Growth percentage: {percentage:.2f}%")


def main():
    while True:
        print("\n" + "=" * 38)
        print(" INSTAGRAM GROWTH ASSISTANT")
        print("=" * 38)

        print("1. Generate Reel Ideas")
        print("2. Generate Captions")
        print("3. Generate Hashtags")
        print("4. Create Weekly Plan")
        print("5. Record Follower Count")
        print("6. View Growth Report")
        print("0. Exit")

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            choose_idea()
        elif choice == "2":
            generate_caption()
        elif choice == "3":
            generate_hashtags()
        elif choice == "4":
            weekly_plan()
        elif choice == "5":
            log_followers()
        elif choice == "6":
            growth_report()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
