# Email List Cleaner

A simple open source Python tool for cleaning email datasets and improving data quality.

## Features

* Remove duplicate email addresses
* Detect common invalid email formats
* Remove extra whitespace
* Preserve original CSV columns
* Generate a cleaned CSV file
* Display a summary of cleaning results
* No external Python libraries required

## Requirements

Python 3 and a CSV file containing an email column.

## How to Use

1. Download or clone this repository.
2. Prepare your input CSV file.
3. Run the following command:

    python cleaner.py sample.csv cleaned.csv

4. Open cleaned.csv to view the results.

Always use different input and output filenames.

## Sample Test Results

* Total records: 6
* Valid formats: 4
* Duplicates removed: 1
* Invalid formats removed: 1

## Limitations

This tool performs basic email format checks. It does not verify mailbox existence or email deliverability.

## Project Goal

Help freelancers, researchers, and data management professionals clean email datasets efficiently while keeping their data private.

## Future Improvements

* Improved email format validation
* Automated tests
* Excel file support
* Browser interface
* Detailed cleaning reports

## Contributions

Suggestions, bug reports, and genuine community contributions are welcome.

## License

MIT License.

## Maintainer

SamiAutomation
