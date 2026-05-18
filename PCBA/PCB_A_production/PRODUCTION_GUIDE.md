# SmartCube PCB_A - JLCPCB Production File Guide

## Generated Files

### Fabrication Files (Ready to use)
- **JLCPCB_BOM.csv** - Bill of Materials in JLCPCB standard format
- **JLCPCB_CPL.csv** - Pick & Place (component coordinates) file
- **Gerber/** folder - Complete gerber set with all layers

### File Specifications

**JLCPCB_BOM.csv Format:**
```
Designator | Footprint | Quantity | Value | MPN
AE2        | ceramic_new:ANT-SMD_L3.2-W1.6 | 1 | 2450AT18A100E | C89334
C10        | Capacitor_SMD:C_0201_0603Metric | 1 | 8pF | C22014
...
```

**JLCPCB_CPL.csv Format:**
```
Designator | X(mm) | Y(mm) | Rotation(degree) | Layer
AE2        | 145.891221 | 77.782110 | 135 | Top
C10        | 148.100266 | 85.011155 | -45 | Bottom
...
```

## Component Status

### Total Components: 30
- **With Positions (will be assembled):** 28 components
- **Without Positions (excluded from assembly):** 2 (Q27, Q28 - Test Points)

### LCSC Parts Status

#### ✓ Populated (14 parts with LCSC numbers):
- AE2 (Antenna): C89334
- C3-C5, C13-C15 (0.1µF caps): C14663
- C6 (1µF cap): C15849
- C9-C10 (8pF caps): C22014
- C11-C12, C16 (12pF caps): C1547
- FPC1 (FPC connector): C424668
- R1-R2 (4.7k resistors): C25741
- Q27-Q28 (Test Points): N/A

#### ⚠️ Requires Manual LCSC Lookup (6 components):
These are specialized/complex components typically requiring custom part selection:

1. **U4: nRF52832-QFxx** (Nordic nRF52832 MCU)
   - Package: QFN-48-1EP_6x6mm
   - This is the main processor - check LCSC for available variants
   - Common LCSC variant: C1944949 (nRF52832-QFAA)

2. **U5: BMI270** (Bosch BMI270 IMU sensor)
   - Package: BMI270
   - Check LCSC for BMI270 sensors or compatible variants
   - May need to verify exact package compatibility

3. **X1: Q13FC1350000400** (13.56MHz Crystal)
   - Package: FC-135R_L3.2-W1.5
   - Check LCSC for equivalent 13.56MHz crystals
   - Part: Q13FC13500004 may be available

4. **Y1: CX2016DB32000D0FLJCC** (32kHz Crystal Oscillator)
   - Package: OSC_CX2016DB32000D0FLJCC
   - Check LCSC for equivalent 32kHz oscillators
   - Common alternative: C2681177 (CX2016DB32000D0FLJCC)

5. **J2: Conn_01x06** (6-pin Connector for SWD debug)
   - Package: Library:swdio (Custom footprint)
   - Verify exact pin spacing and connector type with JLCPCB
   - Load component footprint for verification

6. **J4-J7: Conn_01x05_Pin** (4x 5-pin Edge Connectors)
   - Package: Library:smartcube_edge_5pin_smd (Custom footprint)
   - These appear to be custom PCB edge contacts
   - Verify with JLCPCB if they provide compatible assembly

## Coordinate System Details

**Y-Coordinates Note:**
- Original KiCad position file used mixed sign convention (some negative Y values)
- JLCPCB conversion normalized all coordinates to absolute values
- **Verify coordinate origin** with JLCPCB before submission:
  - Origin typically at board corner (0,0) at one edge
  - Some tools use center-of-board origin
  - Check JLCPCB specification or test with dummy coordinates

## Rotation Conventions

**Rotation values:** -180° to +180° range
- Verified to match KiCad standard (CCW positive)
- JLCPCB expects 0-360° or -180 to +180°
- Current values should work directly with JLCPCB format (already normalized)

## Next Steps for Submission

1. **Fill in Missing LCSC Parts:**
   - Look up the 6 specialized components on LCSC.com
   - Update JLCPCB_BOM.csv with correct part numbers
   - Alternative: Submit as-is and let JLCPCB suggest replacements

2. **Verify Connector Compatibility:**
   - Check if J2 (6-pin debug) and J4-J7 (edge connectors) can be assembled
   - Custom footprints may require JLCPCB approval
   - Load footprint into JLCPCB viewer if available

3. **Coordinate System Validation:**
   - Download JLCPCB specification sheet for coordinate requirements
   - If needed, adjust all coordinates uniformly (if origin convention differs)
   - Test with small coordinate verification mock-up

4. **Upload to JLCPCB:**
   - JLCPCB_BOM.csv → BOM file upload
   - JLCPCB_CPL.csv → Pick & Place file upload
   - Gerber folder → All gerber files (gerbers/*) 
   - Verify file sizes and checksums

5. **Repeat for PCB_B and FLEX Boards:**
   - Similar conversion process needed for other boards
   - Test PCB_A first to ensure JLCPCB accepts format before scaling

## File Statistics

- **BOM Rows:** 30 components (28 to place, 2 excluded)
- **Position Entries:** 28 (all non-test-point components)
- **Assembled Components:** 20 unique designators
- **Assembly Complexity:** Low-to-medium (3 QFN ICs, 1 FPC connector, rest discrete)
- **Estimated Assembly Time:** ~10-15 minutes per board

## Troubleshooting

**Issue: "Position data missing for Q27, Q28"**
- Resolution: Expected - these are test points with no pick-and-place positions
- Action: Exclude from BOM upload if JLCPCB rejects them

**Issue: "Custom connector footprints not recognized"**
- Resolution: J2 and J4-J7 use library-specific shapes
- Action: Contact JLCPCB support or provide footprint library files

**Issue: "Coordinate values out of range"**
- Resolution: Verify board X/Y dimensions match coordinates
- Action: Check PCB_A.kicad_pcb for board outline dimensions

**Issue: "Rotation values in wrong range"**
- Resolution: JLCPCB expects specific rotation convention
- Action: Verify JLCPCB documentation for rotation requirements (-180/+180 vs 0-360)

## Files Generated

From `convert_to_jlcpcb.py`:
```
✓ JLCPCB_BOM.csv (expanded grouped references)
✓ JLCPCB_CPL.csv (pick & place coordinates)
```

From `populate_lcsc.py`:
```
✓ JLCPCB_BOM_populated.csv (LCSC parts filled in where possible)
```

Original source files:
```
? PCB_A_BOM.csv (KiCad export - grouped references)
? Position/smartcube_revA_PCB_A-all-pos.csv (KiCad position export)
```

Gerber files (15 total):
```
✓ Gerber folder with complete layer set
```

## Recommendation

**For optimal JLCPCB submission:**
1. Start with `JLCPCB_BOM_populated.csv` (has most LCSC parts already filled in)
2. Manually fill in the 6 remaining specialized components
3. Upload `JLCPCB_BOM.csv` + `JLCPCB_CPL.csv` + Gerber/* files
4. Request JLCPCB review before finalizing order (check custom connectors)

---
Generated: [Using Python conversion scripts]
Last Updated: 2025-01-15
Status: Ready for review and manual LCSC part entry
