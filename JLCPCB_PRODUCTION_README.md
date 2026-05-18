# SmartCube JLCPCB Production Files - Complete Guide

## Project Status: PCB_A Ready | PCB_B & FLEX Need Export

### Summary

Your SmartCube project has **3 separate boards**:
1. **PCB_A** - Main processor board (30 components) ✅ READY
2. **PCB_B** - Secondary board (4 components) ⏳ Needs export
3. **FLEX** - Flexible connector board (4 components) ⏳ Needs export

---

## PCB_A - PRODUCTION READY ✅

**Location:** `PCBA/PCB_A_production/`

**Files Generated:**
- ✅ `JLCPCB_BOM.csv` - Bill of Materials (30 components)
- ✅ `JLCPCB_BOM_populated.csv` - BOM with LCSC parts filled in (20 parts have LCSC#)
- ✅ `JLCPCB_CPL.csv` - Pick & Place coordinates (28 placed components)
- ✅ `Gerber/*` - Complete gerber set (15 files, all layers)
- ✅ `PRODUCTION_GUIDE.md` - Detailed component info

**Next Action for PCB_A:**
1. Review `JLCPCB_BOM_populated.csv` - most LCSC parts are auto-filled
2. Manually fill in 6 specialized components (see PRODUCTION_GUIDE.md)
3. Upload to JLCPCB:
   - BOM file: `JLCPCB_BOM_populated.csv`
   - Pick & Place: `JLCPCB_CPL.csv`
   - Gerbers: All files from `Gerber/` folder

---

## PCB_B - REQUIRES EXPORT ⏳

**Source:** `PCBB/smartcube_revA_PCB_B.kicad_pcb`

**What needs to be done:**
1. Open `PCBB/smartcube_revA_PCB_B.kicad_pcb` in KiCad
2. Export Bill of Materials:
   - **File → Fabrication Outputs → Bill of Materials**
   - Save as `PCBB/PCB_B_production/PCB_B_BOM.csv`
3. Export Pick & Place (positions):
   - **File → Fabrication Outputs → Position (.csv or .txt)**
   - Save as `PCBB/PCB_B_production/Position/smartcube_revA_PCB_B-all-pos.csv`
4. Generate Gerbers:
   - **File → Fabrication Outputs → Gerbers** (select all layers)
   - Save to `PCBB/PCB_B_production/Gerber/`

**Then run conversion:**
```powershell
cd c:\Users\capis\Desktop\server\smartcube_revA\smartcube_revA\smartcube_revA

# Convert PCB_B (update script first with new paths)
python convert_to_jlcpcb.py
```

---

## FLEX (TAB) BOARD - REQUIRES EXPORT ⏳

**Source:** `PCBC/smartcube_revA_Flex.kicad_pcb`

**What needs to be done:**
Same as PCB_B:
1. Open `PCBC/smartcube_revA_Flex.kicad_pcb` in KiCad
2. Export BOM to `PCBC/PCB_C_production/PCB_C_BOM.csv`
3. Export positions to `PCBC/PCB_C_production/Position/smartcube_revA_Flex-all-pos.csv`
4. Generate Gerbers to `PCBC/PCB_C_production/Gerber/`

---

## Detailed Instructions for PCB_B Export

### Step 1: Open PCB_B Project
```
File → Open Recent → smartcube_revA_PCB_B.kicad_pcb
(or navigate to PCBB/smartcube_revA_PCB_B.kicad_pcb)
```

### Step 2: Export Fabrication Files
In KiCad PCB Editor:

**For BOM:**
1. Click **File** menu
2. Select **Fabrication Outputs** → **Bill of Materials**
3. Choose CSV format
4. Save location: `PCBB/PCB_B_production/PCB_B_BOM.csv`
   - Create `PCB_B_production` folder first if it doesn't exist

**For Pick & Place (CPL):**
1. Click **File** menu
2. Select **Fabrication Outputs** → **Position (.csv)**
3. Uncheck "Omit Unselected Elements" if you want all components
4. Check "CSV format"
5. Save location: `PCBB/PCB_B_production/Position/smartcube_revA_PCB_B-all-pos.csv`
   - Create `Position` subfolder first

**For Gerbers:**
1. Click **File** menu
2. Select **Fabrication Outputs** → **Gerbers**
3. Make sure all layers are selected (F.Cu, B.Cu, masks, silkscreen, edges, internal, etc.)
4. Output folder: `PCBB/PCB_B_production/Gerber/`

### Step 3: Same process for FLEX board
Repeat all steps with `PCBC/smartcube_revA_Flex.kicad_pcb`

---

## Automated Conversion (After Export)

Once you've exported BOM and positions for PCB_B and FLEX:

### Create Updated Conversion Script

Edit paths in `convert_to_jlcpcb.py` to support batch conversion, OR create variant scripts:

```python
# For PCB_B
base_dir = r"c:\Users\capis\Desktop\server\smartcube_revA\smartcube_revA\smartcube_revA\PCBB\PCB_B_production"
bom_input = os.path.join(base_dir, "PCB_B_BOM.csv")
pos_input = os.path.join(base_dir, "Position", "smartcube_revA_PCB_B-all-pos.csv")
bom_output = os.path.join(base_dir, "JLCPCB_BOM.csv")
cpl_output = os.path.join(base_dir, "JLCPCB_CPL.csv")
```

Then run same conversion steps.

---

## File Organization Structure (After All Exports)

```
smartcube_revA/
├── PCBA/
│   └── PCB_A_production/          ✅ COMPLETE
│       ├── JLCPCB_BOM.csv
│       ├── JLCPCB_BOM_populated.csv
│       ├── JLCPCB_CPL.csv
│       ├── Gerber/
│       │   └── *.gbr (15 files)
│       ├── Position/
│       └── PRODUCTION_GUIDE.md
│
├── PCBB/
│   └── PCB_B_production/          ⏳ Create folder & export files
│       ├── PCB_B_BOM.csv
│       ├── Position/
│       │   └── smartcube_revA_PCB_B-all-pos.csv
│       └── Gerber/
│
└── PCBC/
    └── PCB_C_production/          ⏳ Create folder & export files
        ├── PCB_C_BOM.csv
        ├── Position/
        │   └── smartcube_revA_Flex-all-pos.csv
        └── Gerber/
```

---

## JLCPCB Upload Checklist

For **each board** (PCB_A, PCB_B, FLEX):

- [ ] **BOM File**: `JLCPCB_BOM.csv` or `JLCPCB_BOM_populated.csv`
  - Header: `Designator,Footprint,Quantity,Value,MPN`
  - Check all component MPN/LCSC parts are filled in

- [ ] **Pick & Place File**: `JLCPCB_CPL.csv`
  - Header: `Designator,X(mm),Y(mm),Rotation(degree),Layer`
  - Verify all components have coordinates
  - Check Layer is "Top" or "Bottom" (not "top"/"bottom")

- [ ] **Gerber Files**: All from `Gerber/` folder
  - F.Cu (front copper)
  - B.Cu (back copper)
  - F.Mask (front mask)
  - B.Mask (back mask)
  - F.SilkS (front silkscreen)
  - B.SilkS (back silkscreen)
  - Edge.Cuts (board outline)
  - Internal layers (In1.Cu, In2.Cu, In3.Cu, In4.Cu)
  - Job file (.gbr or .gbrjob)
  - Paste layers (F.Paste, B.Paste) if applicable

- [ ] **Verify**: 
  - Board outline matches PCB dimensions
  - All components visible in preview
  - No warnings about missing parts
  - Coordinates in valid range

---

## Common Issues & Solutions

### Issue 1: KiCad Export Creates Wrong Format
**Solution:** 
- Make sure you're exporting from **File → Fabrication Outputs**, not Print/Export
- Check CSV encoding is UTF-8 in export dialog
- Verify headers match expected format

### Issue 2: Position Coordinates Out of Range
**Solution:**
- Check PCB board dimensions (should be ~150x150mm based on current coordinates)
- Verify origin point with JLCPCB documentation
- May need to flip Y axis or adjust coordinates

### Issue 3: Gerber Files Missing Layers
**Solution:**
- Rerun gerber export
- Make sure to select ALL layers in the export dialog
- Check that Internal copper layers (In1-In4) are included

### Issue 4: LCSC Parts Not Found
**Solution:**
- Use alternative LCSC parts with same specs
- Contact JLCPCB with part specifications if no match found
- Some specialized components may require pre-approval

---

## Next Immediate Steps (Priority Order)

1. ✅ **Review PCB_A files** (already ready)
   - Open `PCBA/PCB_A_production/PRODUCTION_GUIDE.md`
   - Review components needing LCSC lookup

2. ⏳ **Export PCB_B files** (takes ~10 min)
   - Open KiCad, export BOM/Position/Gerbers
   - Create production folder structure

3. ⏳ **Convert PCB_B to JLCPCB format** (automated)
   - Run conversion script with updated paths
   - Review output BOM and CPL

4. ⏳ **Export FLEX board files** (same as PCB_B)

5. ⏳ **Convert FLEX to JLCPCB format** (same as PCB_B)

6. ✅ **Upload all three boards to JLCPCB**
   - Start with PCB_A for testing
   - Adjust coordinates if needed based on feedback
   - Replicate settings for PCB_B and FLEX

---

## Technical Notes

### KiCad Coordinate System
- Origin typically at board corner (0,0)
- X increases left-to-right
- Y increases bottom-to-top
- Rotation: 0° = no rotation, 90° = CCW, -90° = CW

### JLCPCB Requirements
- BOM format: CSV with specific headers
- CPL format: Designator, X, Y, Rotation, Layer
- Coordinates in millimeters
- Layer names: "Top" or "Bottom" (case-sensitive)
- Rotation range: typically -180 to +180 degrees

### Board Configuration
- **Layer Count:** 6 layers (F.Cu, In1.Cu, In2.Cu, In3.Cu, In4.Cu, B.Cu)
- **Stackup:** Power/signal/power/power/signal configuration
- **Via Types:** Standard PTH vias, potentially microvias
- **Min Trace/Space:** Verify with JLCPCB manufacturing capabilities

### Component Assembly Notes
- **Test Points** (Q27, Q28): Excluded from assembly (just PCB pads)
- **Custom Connectors** (J2, J4-J7): May require JLCPCB verification
- **Specialized ICs** (U4, U5, X1, Y1): Need LCSC part verification
- **Standard Passives** (C, R): All LCSC parts auto-filled

---

## Files Reference

### Python Scripts Used
- `convert_to_jlcpcb.py` - Main conversion (grouped refs to individual rows)
- `populate_lcsc.py` - Auto-fill LCSC parts for standard components

### Documentation
- `PRODUCTION_GUIDE.md` - Detailed PCB_A component guide
- This file (`JLCPCB_PRODUCTION_README.md`) - Overall project guide

### Source Data
- Original KiCad exports for PCB_A: 
  - `PCBA/PCB_A_production/PCB_A_BOM.csv`
  - `PCBA/PCB_A_production/Position/smartcube_revA_PCB_A-all-pos.csv`

---

## Support & Questions

If you encounter issues:
1. Check JLCPCB documentation for your specific requirements
2. Verify board dimensions and coordinate ranges
3. Contact JLCPCB support for custom component/connector questions
4. Check component datasheets for pinout verification

Estimated timeline:
- PCB_A review & LCSC lookup: 10-15 minutes
- PCB_B export & conversion: 15-20 minutes  
- FLEX export & conversion: 15-20 minutes
- JLCPCB upload & verification: 20-30 minutes
- **Total:** ~1 hour for all three boards

---

**Status:** PCB_A complete and ready. PCB_B and FLEX await KiCad exports.
**Last Updated:** 2025-01-15
**Prepared For:** JLCPCB Fabrication & Assembly
