# FCC Amateur Radio Technician Call Sign Generator

A command-line Python utility that handles the exact mathematical and legal logic of FCC Part 97 rules to generate every valid, theoretical **1x3 (Group C)** and **2x3 (Group D)** amateur radio call sign.

This script filters out all restricted blocks, regional exclusions, and reserved agency prefixes, allowing you to generate custom, localized dictionaries for vanity call sign hunting or database cross-referencing.

## Features

- **Strict FCC Rule Enforcement**: Handles general suffix exclusions (`SOS`, Q-signals, and 2x3 experimental `X` suffixes) alongside multi-variable restrictions (e.g., FEMA blocks, Antarctic military allocations, and `KP`/`WP` digit constraints).
- **Region Filtering**: Filter by specific FCC call sign districts (0–9) or generate the entire United States footprint.
- **Format Control**: Isolate just the `1x3` configurations, the broader `2x3` pool, or pull both.

---

## FCC Part 97 Logic Applied

The generator strictly maintains the following standard and niche FCC database exclusions:

### Global Suffix Exclusions

- **Distress Signals**: Omits the `SOS` suffix across all combinations.
- **Q-Signals**: Omits all suffixes from `QRA` through `QUZ` to prevent interference with operating codes.

### 1x3 Formats (Group C)

- Limits prefixes strictly to `K`, `N`, and `W`.

### 2x3 Formats (Group D)

- **Prefix Restrictions**: Limits base prefixes to `KA-KZ` and `WA-WZ`. Automatically excludes `AA-AL` and `NA-NZ` blocks per Technician/General assignment rules.
- **Reserved Institutional Prefixes**: Excludes `WC`, `WK`, `WM`, `WR`, and `WT` (reserved for RACES, repeaters, and specific agency use).
- **Experimental Restrictions**: Excludes all suffixes starting with `X`.
- **Possession/Territorial Constraints**: Disallows the prefixes `KP` and `WP` from pairing with the digits `0`, `6`, `7`, `8`, or `9`.
- **Specific Agency/Geographic Blocks**:
  - Excludes `KF0EMA-KF9EMA` & `WF0EMA-WF9EMA` (FEMA)
  - Excludes `KC4AAA-KC4AAF` & `KC4USA-KC4USZ` (Antarctic Stations)
  - Excludes `KL9KAA-KL9KHZ` (Alaskan Reserves)

---

## Usage

### Prerequisites

- Python 3.6 or higher (No external dependencies required).

### Execution Examples

**1. Generate everything (All Regions, Both Formats)**
By default, the script processes all 10 FCC regions, both formats, and saves a `valid_callsigns.txt` file in the same directory:

```bash
python generate_callsigns.py

```

**2. Target a Specific Region (e.g., Region 7 for the Pacific Northwest)**

```bash
python generate_callsigns.py --region 7

```

**3. Isolate 1x3 Formats Only**

```bash
python generate_callsigns.py --format 1x3

```

**4. Specify a Custom Output Path**

```bash
python generate_callsigns.py -r 7 -f 1x3 -o /path/to/output/pnw_vanity_options.txt

```

### Command Line Arguments Reference

| Short Flag | Long Flag  | Type  | Choices              | Default               | Description                                                             |
| ---------- | ---------- | ----- | -------------------- | --------------------- | ----------------------------------------------------------------------- |
| `-r`       | `--region` | `str` | `0`-`9`, `all`       | `all`                 | Specific call sign district digit to filter by.                         |
| `-f`       | `--format` | `str` | `1x3`, `2x3`, `both` | `both`                | The layout structure of the generated call signs.                       |
| `-o`       | `--output` | `str` | _Path string_        | `valid_callsigns.txt` | Destination file path for the results. Defaults to the script's folder. |

---

## License

This project is open-source and available under the [MIT License](https://www.google.com/search?q=LICENSE).
