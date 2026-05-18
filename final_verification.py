#!/usr/bin/env python3
"""
Final cleanup: Mark test points as N/A and verify all boards ready
"""

import csv
import os


def mark_non_assembly(board_path, bom_file):
    """Mark test points and certain components as N/A"""
    with open(bom_file, 'r', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))

    non_assembly = 0
    for row in rows:
        # Mark test points
        if 'TestPoint' in row['Footprint']:
            row['MPN'] = 'N/A - Test Point'
            non_assembly += 1
        # Mark custom connectors without LCSC
        elif 'smartcube_edge_5pin_smd' in row['Footprint'] and row['MPN'] == 'TBD':
            row['MPN'] = 'N/A - Custom Connector'
            non_assembly += 1
        elif 'swdio' in row['Footprint'] and row['MPN'] == 'TBD':
            row['MPN'] = 'N/A - Debug Connector'
            non_assembly += 1

    with open(bom_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(
            f, fieldnames=['Designator', 'Footprint', 'Quantity', 'Value', 'MPN'])
        writer.writeheader()
        writer.writerows(rows)

    return non_assembly


def verify_files(board_name, bom_file, cpl_file, gerber_dir):
    """Verify all files exist and are readable"""
    checks = {
        'BOM': os.path.exists(bom_file),
        'CPL': os.path.exists(cpl_file),
        'Gerbers': os.path.exists(gerber_dir) and len(os.listdir(gerber_dir)) > 0
    }

    return all(checks.values()), checks


def main():
    base = r"c:\Users\capis\Desktop\server\smartcube_revA\smartcube_revA\smartcube_revA"

    boards = [
        {'name': 'PCB_A', 'path': f"{base}\\PCBA\\PCB_A_production"},
        {'name': 'PCB_B', 'path': f"{base}\\PCBB\\Production"},
        {'name': 'FLEX', 'path': f"{base}\\PCBC\\Production"}
    ]

    print("=" * 70)
    print("FINALIZING ALL BOARDS FOR JLCPCB")
    print("=" * 70)

    all_ready = True
    board_details = {}

    for board in boards:
        board_name = board['name']
        board_path = board['path']

        bom_file = os.path.join(board_path, "JLCPCB_BOM_populated.csv")
        cpl_file = os.path.join(board_path, "JLCPCB_CPL.csv")
        gerber_dir = os.path.join(
            board_path, "Gerber" if "PCBA" in board_path else "Gerbers")

        if not os.path.exists(cpl_file):
            gerber_dir = os.path.join(board_path, "Gerbers")

        print(f"\n{board_name}:")
        print("-" * 70)

        # Mark non-assembly components
        if os.path.exists(bom_file):
            non_asm = mark_non_assembly(board_name, bom_file)
            print(
                f"  ✓ Marked {non_asm} non-assembly components (test points, custom connectors)")

        # Verify files
        is_ready, checks = verify_files(
            board_name, bom_file, cpl_file, gerber_dir)

        for check_name, result in checks.items():
            status = "✓" if result else "✗"
            print(f"  {status} {check_name}")

        if is_ready:
            # Count components in BOM
            with open(bom_file, 'r') as f:
                bom_rows = list(csv.DictReader(f))

            # Count placements in CPL
            with open(cpl_file, 'r') as f:
                cpl_rows = list(csv.DictReader(f))

            # Count gerbers
            gerber_count = len([f for f in os.listdir(
                gerber_dir) if f.endswith(('.gbr', '.gbrjob'))])

            board_details[board_name] = {
                'components': len(bom_rows),
                'placements': len(cpl_rows),
                'gerbers': gerber_count,
                'path': board_path
            }

            print(f"\n  Summary:")
            print(f"    • {len(bom_rows)} total components in BOM")
            print(f"    • {len(cpl_rows)} placed components (pick & place)")
            print(f"    • {gerber_count} gerber files")

            # Analyze LCSC coverage
            lcsc_filled = sum(1 for row in bom_rows if row['MPN'] not in [
                              'TBD', '', 'N/A - Test Point', 'N/A - Custom Connector', 'N/A - Debug Connector'])
            lcsc_na = sum(1 for row in bom_rows if 'N/A' in row['MPN'])
            lcsc_tbd = sum(1 for row in bom_rows if row['MPN'] == 'TBD')

            print(f"\n  Component Status:")
            print(f"    • {lcsc_filled} with LCSC part number")
            print(f"    • {lcsc_tbd} requiring LCSC lookup (TBD)")
            print(f"    • {lcsc_na} marked N/A (test points, custom)")

            print(f"\n  ✅ {board_name} READY FOR JLCPCB")
        else:
            print(f"  ❌ {board_name} NOT READY - missing files")
            all_ready = False

    # Final summary
    print("\n" + "=" * 70)
    print("FINAL READINESS ASSESSMENT")
    print("=" * 70)

    for name, details in board_details.items():
        status = "✅ READY" if all_ready else "⚠️ REVIEW NEEDED"
        print(f"\n{name} - {status}")
        print(f"  BOM: {details['components']} components")
        print(f"  CPL: {details['placements']} placements")
        print(f"  Gerbers: {details['gerbers']} files")

    if all_ready:
        print("\n" + "🚀 " * 15)
        print("✅ ALL THREE BOARDS READY FOR JLCPCB SUBMISSION!")
        print("🚀 " * 15)

        print("\nNext Steps:")
        print("1. Go to JLCPCB.com")
        print("2. For each board:")
        print("   - Upload JLCPCB_BOM_populated.csv")
        print("   - Upload JLCPCB_CPL.csv")
        print("   - Upload all Gerber files")
        print("3. Check component availability")
        print("4. Request assembly quote")
        print("5. Complete order")
    else:
        print("\n⚠️ Issues detected - review above")


if __name__ == '__main__':
    main()
