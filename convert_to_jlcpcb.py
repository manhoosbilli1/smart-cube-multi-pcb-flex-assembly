#!/usr/bin/env python3
"""
Convert KiCad BOM and position files to JLCPCB format
Handles:
- Expanding grouped references (C3,C4,C5 -> individual rows)
- Matching positions from CPL file
- Normalizing coordinate system
"""

import csv
import os
from pathlib import Path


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
            lcsc_part = row['LCSC Part'].strip('"').strip()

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

            # Convert side to layer format (top/bottom -> Top/Bottom for JLCPCB)
            layer = 'Top' if side == 'top' else 'Bottom'

            # JLCPCB expects positive Y coordinates
            # KiCad may use negative Y - we keep as-is but document this
            positions[ref] = {
                'X': posx,
                'Y': abs(posy),  # Use absolute value for safety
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
            # Consolidate LCSC part to MPN field
            mpn = comp['LCSC'] if comp['LCSC'] else 'TBD'
            writer.writerow({
                'Designator': comp['Designator'],
                'Footprint': comp['Footprint'],
                'Quantity': 1,
                'Value': comp['Value'],
                'MPN': mpn
            })


def write_jlcpcb_cpl(cpl_path, components, positions):
    """Write CPL (pick and place) in JLCPCB format"""
    with open(cpl_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(
            f, fieldnames=['Designator', 'X(mm)', 'Y(mm)', 'Rotation(degree)', 'Layer'])
        writer.writeheader()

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
                print(f"WARNING: Position not found for {ref}")


def main():
    base_dir = r"c:\Users\capis\Desktop\server\smartcube_revA\smartcube_revA\smartcube_revA\PCBA\PCB_A_production"

    # Input files
    bom_input = os.path.join(base_dir, "PCB_A_BOM.csv")
    pos_input = os.path.join(base_dir, "Position",
                             "smartcube_revA_PCB_A-all-pos.csv")

    # Output files
    bom_output = os.path.join(base_dir, "JLCPCB_BOM.csv")
    cpl_output = os.path.join(base_dir, "JLCPCB_CPL.csv")

    print(f"Reading KiCad BOM from: {bom_input}")
    print(f"Reading position file from: {pos_input}")

    # Read input files
    components = read_kicad_bom(bom_input)
    positions = read_position_file(pos_input)

    print(f"\nParsed {len(components)} components from BOM")
    print(f"Parsed {len(positions)} position entries")

    # Write output files
    write_jlcpcb_bom(bom_output, components)
    print(f"\nWrote JLCPCB BOM to: {bom_output}")

    write_jlcpcb_cpl(cpl_output, components, positions)
    print(f"Wrote JLCPCB CPL to: {cpl_output}")

    # Print summary
    print("\n=== Component Summary ===")
    print(f"Total components: {len(components)}")
    components_with_pos = sum(
        1 for c in components if c['Designator'] in positions)
    print(f"Components with position data: {components_with_pos}")

    missing_lcsc = sum(1 for c in components if not c['LCSC'])
    print(f"\nComponents missing LCSC part numbers: {missing_lcsc}")
    if missing_lcsc > 0:
        print("Missing LCSC for:")
        for c in sorted(components, key=lambda x: x['Designator']):
            if not c['LCSC']:
                print(
                    f"  - {c['Designator']}: {c['Value']} ({c['Footprint']})")


if __name__ == '__main__':
    main()
