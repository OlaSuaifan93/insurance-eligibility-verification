
from typing import Optional
from app.extraction.ocr import extract_text_with_positions


FIELD_LABELS = {
    "subscriber_name": ["subscriber", "name:"],
    "member_id": ["member", "id:"],
    "group_number": ["group", "number:"],
    "payer": ["payer:"],
    "plan": ["plan:"],
    "effective_date": ["coverage", "effective", "date:"],
}


def group_words_into_lines(words: list) -> list:
    """
    Group OCR words that belong to approximately the same line.
    """

    lines = []

    for word in sorted(words, key=lambda item: (item["y"], item["x"])):
        matched_line = None

        for line in lines:
            if abs(line[0]["y"] - word["y"]) <= 12:
                matched_line = line
                break

        if matched_line is None:
            lines.append([word])
        else:
            matched_line.append(word)

    for line in lines:
        line.sort(key=lambda item: item["x"])

    return lines


def find_label(lines: list, label_words: list) -> Optional[dict]:
    """
    Find a label using consecutive OCR words.
    """

    for line in lines:
        line_text = [word["text"].lower() for word in line]

        for i in range(len(line_text) - len(label_words) + 1):
            candidate = line_text[i:i + len(label_words)]

            if candidate == [word.lower() for word in label_words]:
                return {
                    "x": line[i]["x"],
                    "y": line[i]["y"],
                    "line": line
                }

    return None


def find_value(lines: list, label: dict) -> Optional[str]:
    label_x = label["x"]
    label_y = label["y"]

    # Identify which column contains the label.
    is_left_column = label_x < 600

    candidates = []

    for line in lines:
        line_y = line[0]["y"]

        if not (label_y < line_y <= label_y + 70):
            continue

        matching_words = [
            word for word in line
            if word["x"] >= label_x - 10
            and (not is_left_column or word["x"] < 600)
        ]

        if matching_words:
            candidates.append((line_y, matching_words))

    if not candidates:
        return None

    _, selected_words = min(candidates, key=lambda item: item[0])

    return " ".join(word["text"] for word in selected_words)

def parse_insurance_card(image_path: str) -> dict:
    """
    Extract structured insurance information
    from an insurance card image.
    """

    words = extract_text_with_positions(image_path)
    lines = group_words_into_lines(words)

    insurance_data = {}

    for field, label_words in FIELD_LABELS.items():

        label = find_label(lines, label_words)

        if label:
            insurance_data[field] = find_value(lines, label)
        else:
            insurance_data[field] = None

    return insurance_data
