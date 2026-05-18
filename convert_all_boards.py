#!/usr/bin/env python3
"""
Batch convert all three boards (PCB_A, PCB_B, FLEX) to JLCPCB format
"""

import csv
import os
from pathlib import Path

LCSC_PARTS = {
    # Capacitors
    '0.1uF': 'C14663',
    '10uF': 'C16350',
    '1uF': 'C15849',
    '8pF': 'C22014',
    '12pF': 'C1547',

    # Resistors
    '4.7k': 'C25741',

    # Test points & connectors
    'TestPoint': None,
    'Conn_01x05_Pin': None,
    'Conn_01x06': None,
}


def read_kicad_bom(bom_path):
    """Read KiCad BOM and expand grouped references"""
    components = []
    with open(bom_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            ref = row['Reference'].strip('"').strip()
            qty = int(row['Qty'])
            value = row['Value'].strip('"').strip()
            footprint = row['Footprint'].strip('"').strip()
            lcsc_part = row.get('LCSC Part', '').strip('"').strip()

            # Split grouped references
            refs = [r.strip() for r in ref.split(',')]

            for individual_ref in refs:
                components.append({
                    'Designator': individual_ref,
                    'Value': value,
                    'Footprint': footprint,
                    'LCSC': lcsc_part,
                    'Quantity': 1
                })

    return components


def read_position_file(pos_path):
    """Read KiCad position file"""
    positions = {}
    with open(pos_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            ref = row['Ref'].strip('"').strip()
            posx = float(row['PosX'].strip('"'))
            posy = float(row['PosY'].strip('"'))
            rot = float(row['Rot'].strip('"'))
            side = row['Side'].strip('"').strip().lower()

            layer = 'Top' if side == 'top' else 'Bottom'

            positions[ref] = {
                'X': posx,
                'Y': abs(posy),
                'Rotation': rot,
                'Layer': layer
            }

    return positions


def write_jlcpcb_bom(bom_path, components):
    """Write BOM in JLCPCB format"""
    with open(bom_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(
            f, fieldnames=['Designator', 'Footprint', 'Quantity', 'Value', 'MPN'])
        writer.writeheader()

        for comp in sorted(components, key=lambda x: x['Designator']):
            mpn = comp['LCSC'] if comp['LCSC'] else 'TBD'
            writer.writerow({
                'Designator': comp['Designator'],
                'Footprint': comp['Footprint'],
                'Quantity': 1,
                'Value': comp['Value'],
                'MPN': mpn
            })


def write_jlcpcb_cpl(cpl_path, components, positions):
    """Write CPL in JLCPCB format"""
    with open(cpl_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(
            f, fieldnames=['Designator', 'X(mm)', 'Y(mm)', 'Rotation(degree)', 'Layer'])
        writer.writeheader()

        missing = []
        for comp in sorted(components, key=lambda x: x['Designator']):
            ref = comp['Designator']
            if ref in positions:
                pos = positions[ref]
                writer.writerow({
                    'Designator': ref,
                    'X(mm)': f"{pos['X']:.6f}",
                    'Y(mm)': f"{pos['Y']:.6f}",
                    'Rotation(degree)': f"{pos['Rotation']:.0f}",
                    'Layer': pos['Layer']
                })
            else:
                missing.append(ref)

        return missing


def populate_lcsc(bom_path, output_path):
    """Fill in LCSC parts where possible"""
    with open(bom_path, 'r', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))

    updated = 0
    for row in rows:
        if row['MPN'] == 'TBD':
            value = row['Value'].strip()
            lcsc = LCSC_PARTS.get(value)
            if lcsc:
                row['MPN'] = lcsc
                updated += 1
            elif 'TestPoint' in row['Footprint']:
                row['MPN'] = 'N/A'
                updated += 1

    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(
            f, fieldnames=['Designator', 'Footprint', 'Quantity', 'Value', 'MPN'])
        writer.writeheader()
        writer.writerows(rows)

    return updated


def convert_board(board_name, bom_input, pos_input, output_dir):
    """Convert a single board"""
    print(f"\n{'='*60}")
    print(f"Processing: {board_name}")
    print(f"{'='*60}")

    # Create output directory if needed
    os.makedirs(output_dir, exist_ok=True)

    # Read files
    print(f"Reading BOM from: {bom_input}")
    print(f"Reading positions from: {pos_input}")

    components = read_kicad_bom(bom_input)
    positions = read_position_file(pos_input)

    print(f"✓ Parsed {len(components)} components")
    print(f"✓ Parsed {len(positions)} positions")

    # Write JLCPCB format
    bom_output = os.path.join(output_dir, "JLCPCB_BOM.csv")
    cpl_output = os.path.join(output_dir, "JLCPCB_CPL.csv")
    bom_populated = os.path.join(output_dir, "JLCPCB_BOM_populated.csv")

    write_jlcpcb_bom(bom_output, components)
    print(f"✓ Wrote BOM to: {bom_output}")

    missing = write_jlcpcb_cpl(cpl_output, components, positions)
    print(f"✓ Wrote CPL to: {cpl_output}")
    if missing:
        print(
            f"  ⚠ {len(missing)} components missing positions: {', '.join(missing)}")

    # Populate LCSC
    updated = populate_lcsc(bom_output, bom_populated)
    print(f"✓ Populated {updated} LCSC parts in: {bom_populated}")

    # Summary
    placed = len([c for c in components if c['Designator'] in positions])
    lcsc_count = sum(1 for row in csv.DictReader(
        open(bom_populated)) if row['MPN'] != 'TBD' and row['MPN'] != 'N/A')

    print(f"\nSummary for {board_name}:")
    print(f"  Total components: {len(components)}")
    print(f"  Placed components: {placed}")
    print(f"  Excluded components: {len(components) - placed}")
    print(f"  LCSC parts filled: {lcsc_count}/{len(components)}")


def main():
    base = r"c:\Users\capis\Desktop\server\smartcube_revA\smartcube_revA\smartcube_revA"

    boards = [
        {
            'name': 'PCB_A',
            'bom': f"{base}\\PCBA\\PCB_A_production\\PCB_A_BOM.csv",
            'pos': f"{base}\\PCBA\\PCB_A_production\\Position\\smartcube_revA_PCB_A-all-pos.csv",
            'out': f"{base}\\PCBA\\PCB_A_production"
        },
        {
            'name': 'PCB_B',
            'bom': f"{base}\\PCBB\\PCB_B.csv",
            'pos': f"{base}\\PCBB\\Production\\smartcube_revA_PCB_B-all-pos.csv",
            'out': f"{base}\\PCBB\\Production"
        },
        {
            'name': 'FLEX',
            'bom': f"{base}\\PCBC\\Production\\FLEX-BOM.csv",
            'pos': f"{base}\\PCBC\\Production\\smartcube_revA_Flex-all-pos.csv",
            'out': f"{base}\\PCBC\\Production"
        }
    ]

    for board in boards:
        if os.path.exists(board['bom']) and os.path.exists(board['pos']):
            convert_board(board['name'], board['bom'],
                          board['pos'], board['out'])
        else:
            print(f"\n⚠ Skipping {board['name']}: Missing files")
            if not os.path.exists(board['bom']):
                print(f"  Missing: {board['bom']}")
            if not os.path.exists(board['pos']):
                print(f"  Missing: {board['pos']}")

    print(f"\n{'='*60}")
    print("✅ All boards processed!")
    print(f"{'='*60}")


if __name__ == '__main__':
    main()
