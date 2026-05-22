"""CSV and Google Sheets export. Sheets export is stubbed pending service-account setup."""
import csv
import io
from .models import MCQ


def mcqs_to_csv(mcqs: list[MCQ]) -> str:
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["question", "option_a", "option_b", "option_c", "option_d", "correct", "explanation", "difficulty", "bloom_level"])
    for m in mcqs:
        writer.writerow([
            m.question, *m.options,
            "ABCD"[m.correct_index],
            m.explanation, m.difficulty, m.bloom_level,
        ])
    return buf.getvalue()


def mcqs_to_sheet(mcqs: list[MCQ], sheet_title: str) -> str:
    """Returns the sheet URL. TODO: implement with gspread + service account."""
    raise NotImplementedError("Wire up gspread + GOOGLE_SHEETS_CREDENTIALS_PATH")
