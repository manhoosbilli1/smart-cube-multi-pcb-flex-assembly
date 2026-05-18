#!/usr/bin/env python3
"""
Fill in missing LCSC part numbers for common components
"""

import csv
import os

# Common LCSC part mappings for standard passives (0603/0201 SMD)
LCSC_PARTS = {
    # Capacitors
    '0.1uF': 'C14663',  # 0603 X7R 10V (generic)
    '1uF': 'C15849',    # 0603 X7R 10V
    '8pF': 'C22014',    # 0603 NPO 50V (most common)
    '12pF': 'C1547',    # 0402 NPO (from original BOM)

    # Resistors
    '4.7k': 'C25741',   # 0603 1% 0.1W

    # Test points - typically not assembled
    'TestPoint': None,

    # Custom connectors & parts - need manual lookup
    'Conn_01x06': None,
    'Conn_01x05_Pin': None,
    'FH64MA-7S-0.25SHW': 'C424668',  # From original BOM
}


def update_bom_with_lcsc(bom_path, output_path):
    """Update BOM with LCSC parts"""
    with open(bom_path, 'r', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))

    # Update missing MPNs
    for row in rows:
        if row['MPN'] == 'TBD':
            value = row['Value'].strip()
            header_text = f"{row['Designator']}: {value}"

            # Try to find LCSC part
            lcsc = LCSC_PARTS.get(value)
            if lcsc:
                row['MPN'] = lcsc
                print(f"✓ Updated {header_text} -> {lcsc}")
            else:
                # Try to match by component type
                if 'TestPoint' in row['Footprint']:
                    row['MPN'] = 'N/A'  # Test points excluded from assembly
                    print(
                        f"• {header_text} (TestPoint - excluded from assembly)")
                elif 'Conn' in row['Footprint'] or 'swdio' in row['Footprint']:
                    print(
                        f"? {header_text} (Custom connector - needs manual lookup)")
                else:
                    print(f"? {header_text} (needs manual lookup)")

    # Write updated BOM
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(
            f, fieldnames=['Designator', 'Footprint', 'Quantity', 'Value', 'MPN'])
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nUpdated BOM written to: {output_path}")


if __name__ == '__main__':
    base_dir = r"c:\Users\capis\Desktop\server\smartcube_revA\smartcube_revA\smartcube_revA\PCBA\PCB_A_production"
    bom_path = os.path.join(base_dir, "JLCPCB_BOM.csv")
    output_path = os.path.join(base_dir, "JLCPCB_BOM_populated.csv")

    print("=== Filling in LCSC parts ===\n")
    update_bom_with_lcsc(bom_path, output_path)
