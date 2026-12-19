import json
from pathlib import Path


def load_moods():
    data_path = Path(__file__).resolve().parent.parent / "data" / "moods.json"
    with open(data_path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_three_emotions(moods):
    valid_ids = {item["id"] for item in moods}
    while True:
        raw = input("\nSelect 3 distinct emotion numbers (comma-separated, e.g. 1, 4, 9): ").strip()
        parts = [p.strip() for p in raw.split(",") if p.strip()]
        if len(parts) != 3:
            print("Please enter exactly 3 numbers.")
            continue
        try:
            choices = [int(p) for p in parts]
        except ValueError:
            print("Enter valid integers only.")
            continue
        if len(set(choices)) != 3:
            print("Please choose 3 different numbers.")
            continue
        if not all(c in valid_ids for c in choices):
            print("All numbers must be between 1 and 10.")
            continue
        return choices


def get_selected_reason(moods, chosen_ids):
    id_map = {item["id"]: item for item in moods}
    reason_options = []
    print("\n--- Reasons for your selected emotions ---")
    index = 1
    for cid in chosen_ids:
        entry = id_map[cid]
        print(f"\n[{entry['emotion']}]")
        for reason in entry["reasons"]:
            print(f"  {index}. {reason}")
            reason_options.append((entry, reason))
            index += 1

    while True:
        raw = input(f"\nPick the reason closest to you (1-{len(reason_options)}): ").strip()
        try:
            pick = int(raw)
        except ValueError:
            print("Enter a valid number.")
            continue
        if 1 <= pick <= len(reason_options):
            return reason_options[pick - 1]
        print(f"Number must be between 1 and {len(reason_options)}.")


def get_reflection():
    while True:
        text = input("\nWrite a few words about what you are feeling (not saved anywhere): ").strip()
        if text:
            return text
        print("Please type a brief thought before continuing.")


def main():
    moods = load_moods()

    print("=== Mood Pacifier CLI ===")
    print("Choose the 3 emotions closest to how you feel right now:\n")
    for item in moods:
        print(f"  {item['id']:2d}. {item['emotion']}")

    chosen_ids = get_three_emotions(moods)
    matched_entry, matched_reason = get_selected_reason(moods, chosen_ids)
    get_reflection()

    print("\n" + "=" * 55)
    print(f"Matched Emotion : {matched_entry['emotion']}")
    print(f"Closest Reason  : {matched_reason}")
    print("-" * 55)
    print(f"\"{matched_entry['quote']}\"")
    print(f"  — {matched_entry['author']}")
    print("-" * 55)
    print("Recommended Songs:")
    print(f"  English : {matched_entry['songs']['english']}")
    print(f"  Hindi   : {matched_entry['songs']['hindi']}")
    print(f"  Bengali : {matched_entry['songs']['bengali']}")
    print("=" * 55)


if __name__ == "__main__":
    main()
