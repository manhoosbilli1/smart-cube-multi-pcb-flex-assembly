#!/usr/bin/env python3
"""
Fix column headers for JLCPCB compliance
JLCPCB has specific requirements:
- BOM: Designator, Quantity, Value, Footprint, MPN/LCSC
- CPL: Designator, X, Y, Rotation, Layer
"""

import csv
import os


def fix_bom_headers(input_file, output_file):
    """
    Rename BOM columns to JLCPCB format
    JLCPCB wants: Designator, Quantity, Value, Footprint, MPN
    """
    with open(input_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Reorder columns to JLCPCB spec
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(
            f, fieldnames=['Designator', 'Quantity', 'Value', 'Footprint', 'MPN'])
        writer.writeheader()

        for row in rows:
            writer.writerow({
                'Designator': row['Designator'],
                'Quantity': row['Quantity'],
                'Value': row['Value'],
                'Footprint': row['Footprint'],
                'MPN': row['MPN']
            })


def fix_cpl_headers(input_file, output_file):
    """
    Rename CPL columns to JLCPCB format
    JLCPCB wants: Designator, X, Y, Rotation, Layer
    """
    with open(input_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(
            f, fieldnames=['Designator', 'X', 'Y', 'Rotation', 'Layer'])
        writer.writeheader()

        for row in rows:
            writer.writerow({
                'Designator': row['Designator'],
                'X': row['X(mm)'],
                'Y': row['Y(mm)'],
                'Rotation': row['Rotation(degree)'],
                'Layer': row['Layer']
            })


def main():
    base = r"c:\Users\capis\Desktop\server\smartcube_revA\smartcube_revA\smartcube_revA"

    boards = [
        {'name': 'PCB_A', 'path': f"{base}\\PCBA\\PCB_A_production"},
        {'name': 'PCB_B', 'path': f"{base}\\PCBB\\Production"},
        {'name': 'FLEX', 'path': f"{base}\\PCBC\\Production"}
    ]

    print("=" * 60)
    print("FIXING COLUMN HEADERS FOR JLCPCB")
    print("=" * 60)

    for board in boards:
        board_name = board['name']
        board_path = board['path']

        bom_input = os.path.join(board_path, "JLCPCB_BOM_populated.csv")
        bom_output = os.path.join(board_path, "BOM.csv")

        cpl_input = os.path.join(board_path, "JLCPCB_CPL.csv")
        cpl_output = os.path.join(board_path, "CPL.csv")

        print(f"\n{board_name}:")

        if os.path.exists(bom_input):
            fix_bom_headers(bom_input, bom_output)
            print(
                f"  ✓ Created: BOM.csv (headers: Designator, Quantity, Value, Footprint, MPN)")

        if os.path.exists(cpl_input):
            fix_cpl_headers(cpl_input, cpl_output)
            print(f"  ✓ Created: CPL.csv (headers: Designator, X, Y, Rotation, Layer)")

    print("\n" + "=" * 60)
    print("✅ JLCPCB-COMPLIANT FILES READY!")
    print("=" * 60)
    print("\nNow upload these files to JLCPCB:")
    print("  • BOM.csv (instead of JLCPCB_BOM_populated.csv)")
    print("  • CPL.csv (instead of JLCPCB_CPL.csv)")
    print("  • All gerber files from Gerber/Gerbers/ folder")


if __name__ == '__main__':
    main()
