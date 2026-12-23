
import csv
import re
import sys

pattern = re.compile(
    r"[A-Za-z0-9.!#$%&'*+/=?^_`{|}~\x2d]+@"
    r"[A-Za-z0-9]+(?:[A-Za-z0-9\x2d]*\.)+[A-Za-z]{2,63}"
)

def clean_emails(source, destination):
    seen = set()
    total = duplicates = invalid = valid = 0

    with open(source, encoding="utf_8_sig", newline="") as file:
        reader = csv.DictReader(file)
        fields = reader.fieldnames or []
        email_column = next(
            (f for f in fields if f.strip().lower() == "email"),
            None
        )

        if not email_column:
            raise ValueError("CSV must contain an email column.")

        with open(destination, "w", encoding="utf8", newline="") as output:
            writer = csv.DictWriter(output, fieldnames=fields)
            writer.writeheader()

            for row in reader:
                total += 1
                email = (row.get(email_column) or "").strip()

                if not pattern.fullmatch(email):
                    invalid += 1
                    continue

                key = email.casefold()

                if key in seen:
                    duplicates += 1
                    continue

                seen.add(key)
                row[email_column] = email
                writer.writerow(row)
                valid += 1

    print("Total records:", total)
    print("Valid formats:", valid)
    print("Duplicates removed:", duplicates)
    print("Invalid formats removed:", invalid)
    print("Cleaned file:", destination)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python cleaner.py input.csv output.csv")
    else:
        clean_emails(sys.argv[1], sys.argv[2])
