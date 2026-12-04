from dataclasses import dataclass
from typing import Any

# //////////////////// PARSING & TYPES /////////////////////////
@dataclass
class PrintTemplate:
    template: str

    def can_print(self, barcode: str) -> bool:
        template_chars = list(self.template)

        for i in range(len(barcode)):
            template_index = i % len(template_chars)

            if template_chars[template_index] == "?":
                template_chars[template_index] = barcode[i]

            if barcode[i] != "?" and template_chars[template_index] != barcode[i]:
                return False

        return True



def parse_input(data: str, part: str) -> list[str]:
    return data.split("\n")


# //////////////////// PARTS /////////////////////////

def run_a(data: list[str]):
    total_instructions = 0

    for barcode in data:
        for i in range(1, len(barcode) + 1):
            template = PrintTemplate(barcode[:i])

            if template.can_print(barcode):
                #print(f"Barcode: {barcode} | Template: {template.template}")
                total_instructions += i
                break

    print(total_instructions)

def run_b(data: list[str]):
    barcode = "".join(data)
    template = None

    for i in range(1, len(barcode) + 1):
        template = PrintTemplate(barcode[:i])

        if template.can_print(barcode):
            #print(f"Barcode: {barcode} | Template: {template.template}")
            break

    print(len(template.template))
