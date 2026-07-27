"""
Memory Extractor

Detects user facts that should be remembered.
"""

import re


class MemoryExtractor:

    def __init__(self):

        self.patterns = [
            (
                r"my favorite (.+?) is (.+)",
                lambda m: (f"favorite_{m.group(1).strip().replace(' ','_')}",
                           m.group(2).strip())
            ),
            (
                r"my (.+?) is (.+)",
                lambda m: (m.group(1).strip().replace(" ", "_"),
                           m.group(2).strip())
            ),
            (
                r"i study at (.+)",
                lambda m: ("university", m.group(1).strip())
            ),
            (
                r"i live in (.+)",
                lambda m: ("city", m.group(1).strip())
            ),
            (
                r"i work at (.+)",
                lambda m: ("company", m.group(1).strip())
            )
        ]

    def extract(self, text):

        text = text.lower()

        for pattern, handler in self.patterns:

            match = re.search(pattern, text)

            if match:
                return handler(match)

        return None