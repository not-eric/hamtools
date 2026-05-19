import argparse
import itertools
import os
import sys

def generate_valid_1x3(regions):
    """Generates valid 1x3 (Group C) FCC amateur radio call signs filtered by region."""
    prefixes = ['K', 'N', 'W']
    letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    suffixes = [''.join(s) for s in itertools.product(letters, repeat=3)]
    
    for p in prefixes:
        for n in regions:
            for suffix in suffixes:
                # Exclusion: SOS is a distress signal
                if suffix == "SOS":
                    continue
                # Exclusion: QRA through QUZ are reserved for Q-signals
                if "QRA" <= suffix <= "QUZ":
                    continue
                
                yield f"{p}{n}{suffix}"

def generate_valid_2x3(regions):
    """Generates valid 2x3 (Group D) FCC amateur radio call signs filtered by region."""
    letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    
    # Base prefixes: KA-KZ and WA-WZ
    prefixes = [f"K{c}" for c in letters] + [f"W{c}" for c in letters]
    
    # Exclusion: WC, WK, WM, WR, and WT are reserved for specific uses (RACES/Repeaters)
    reserved_prefixes = {'WC', 'WK', 'WM', 'WR', 'WT'}
    prefixes = [p for p in prefixes if p not in reserved_prefixes]
    
    suffixes = [''.join(s) for s in itertools.product(letters, repeat=3)]
    
    for p in prefixes:
        for n in regions:
            # Exclusion: KP and WP prefixes are restricted from using numbers 0, 6, 7, 8, and 9
            if p in {'KP', 'WP'} and n in {'0', '6', '7', '8', '9'}:
                continue
                
            for suffix in suffixes:
                # Exclusion: 2x3 suffixes starting with 'X' are reserved for Experimental stations
                if suffix.startswith('X'):
                    continue
                # Exclusion: SOS is a distress signal
                if suffix == "SOS":
                    continue
                # Exclusion: QRA through QUZ are reserved for Q-signals
                if "QRA" <= suffix <= "QUZ":
                    continue
                
                # --- Specific FCC Block Exclusions ---
                # KF0EMA-KF9EMA and WF0EMA-WF9EMA (FEMA stations)
                if p in {'KF', 'WF'} and suffix == "EMA":
                    continue
                # KC4AAA-KC4AAF (Antarctic stations)
                if p == 'KC' and n == '4' and ("AAA" <= suffix <= "AAF"):
                    continue
                # KC4USA-KC4USZ (Antarctic military stations)
                if p == 'KC' and n == '4' and ("USA" <= suffix <= "USZ"):
                    continue
                # KL9KAA-KL9KHZ (Specific Alaskan reserve)
                if p == 'KL' and n == '9' and ("KAA" <= suffix <= "KHZ"):
                    continue
                
                yield f"{p}{n}{suffix}"

def main():
    parser = argparse.ArgumentParser(
        description="Generate valid FCC Technician (1x3 and 2x3) call sign combinations with custom filtering."
    )
    
    # Flag for region code (0-9), default to all
    parser.add_argument(
        '-r', '--region', 
        type=str, 
        default='all',
        help="Specific region digit (0-9) to filter by. Default is 'all'."
    )
    
    # Flag for choosing 1x3 or 2x3 outputs, default to both
    parser.add_argument(
        '-f', '--format', 
        type=str, 
        choices=['1x3', '2x3', 'both'], 
        default='both',
        help="Call sign format to generate: '1x3', '2x3', or 'both'. Default is 'both'."
    )
    
    # Flag for file output location, defaulting to same folder as script
    default_output = os.path.join(os.path.dirname(os.path.abspath(__file__)), "valid_callsigns.txt")
    parser.add_argument(
        '-o', '--output', 
        type=str, 
        default=default_output,
        help="Path to the output text file. Default is 'valid_callsigns.txt' in the script's directory."
    )
    
    args = parser.parse_args()
    
    # Parse regions
    if args.region.lower() == 'all':
        regions = [str(n) for n in range(10)]
    else:
        if args.region not in [str(n) for n in range(10)]:
            print(f"Error: Invalid region '{args.region}'. Must be a single digit from 0 to 9, or 'all'.")
            sys.exit(1)
        regions = [args.region]
        
    count_1x3 = 0
    count_2x3 = 0
    
    print(f"Generating call signs (Region: {args.region.upper()}, Format: {args.format})...")
    
    try:
        with open(args.output, "w", encoding="utf-8") as f:
            if args.format in ['1x3', 'both']:
                for callsign in generate_valid_1x3(regions):
                    f.write(f"{callsign}\n")
                    count_1x3 += 1
                    
            if args.format in ['2x3', 'both']:
                for callsign in generate_valid_2x3(regions):
                    f.write(f"{callsign}\n")
                    count_2x3 += 1
    except IOError as e:
        print(f"Error writing to file path '{args.output}': {e}")
        sys.exit(1)

    print("Generation complete!")
    if args.format in ['1x3', 'both']:
        print(f"Total 1x3 generated: {count_1x3:,}")
    if args.format in ['2x3', 'both']:
        print(f"Total 2x3 generated: {count_2x3:,}")
    print(f"Grand Total: {count_1x3 + count_2x3:,}")
    print(f"Results successfully saved to: {args.output}")

if __name__ == "__main__":
    main()
