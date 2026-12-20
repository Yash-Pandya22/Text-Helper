"""ReportWriter class: builds and saves a timestamped report."""
import os
from datetime import datetime

import text_utils


class ReportWriter:
    def __init__(self, source_path, content):
        self.source_path = source_path
        self.content = content
        self.created = datetime.now()

    def build(self):
        words = text_utils.get_words(self.content)
        freq = text_utils.word_frequency(words)
        emails = text_utils.find_emails(self.content)
        lines = [
            "TEXT FILE ANALYZER - REPORT",
            "=" * 40,
            "Generated on : " + self.created.strftime("%d-%m-%Y %H:%M:%S"),
            "Source file  : " + self.source_path,
            "",
            "FILE STATISTICS",
            f"Lines      : {text_utils.count_lines(self.content)}",
            f"Words      : {len(words)}",
            f"Characters : {text_utils.count_characters(self.content)}",
            "",
            f"UNIQUE WORDS ({len(freq)})",
            ", ".join(text_utils.unique_words(words)),
            "",
            "WORD FREQUENCY",
        ]
        lines += [f"{word:<20}{count}" for word, count in sorted(freq.items())]
        lines += ["", "TOP 5 MOST FREQUENT WORDS"]
        lines += [f"{rank}. {word} ({count})" for rank, (word, count) in enumerate(text_utils.top_words(freq), 1)]
        lines += ["", f"EMAIL IDS ({len(emails)})"]
        lines += emails if emails else ["None found"]
        return "\n".join(lines) + "\n"

    def save(self):
        """Write report_YYYYMMDD_HHMMSS.txt (never the original file) and return its name."""
        stamp = self.created.strftime("%Y%m%d_%H%M%S")
        name, number = f"report_{stamp}.txt", 1
        while os.path.exists(name):                  # never overwrite an earlier report
            name = f"report_{stamp}_{number}.txt"
            number += 1
        with open(name, "w", encoding="utf-8") as handle:
            handle.write(self.build())
        return name
