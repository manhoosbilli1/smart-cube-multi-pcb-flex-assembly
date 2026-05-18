# JLCPCB Upload Quick Reference - PCB_A

## Files Ready to Upload Right Now

### Copy These Files for JLCPCB Submission

**Location:** `c:\Users\capis\Desktop\server\smartcube_revA\smartcube_revA\smartcube_revA\PCBA\PCB_A_production\`

---

## File 1: Bill of Materials (BOM)
**Filename:** `JLCPCB_BOM_populated.csv`
- **Upload To:** JLCPCB BOM file upload
- **Size:** 1.64 KB
- **Components:** 30 (includes all parts)
- **LCSC Parts:** 20 pre-filled, 6 empty, 4 N/A

---

## File 2: Pick & Place (CPL)
**Filename:** `JLCPCB_CPL.csv`
- **Upload To:** JLCPCB Pick & Place file upload
- **Size:** 1 KB
- **Placements:** 28 components (Q27, Q28 test points excluded)
- **Format:** Designator, X(mm), Y(mm), Rotation(degree), Layer

---

## File 3: Gerber Files (All)
**Folder:** `Gerber/`
**Upload To:** JLCPCB Gerber file upload

**Include All 16 Files:**
```
smartcube_revA_PCB_A-B_Cu.gbl
smartcube_revA_PCB_A-B_Mask.gbs
smartcube_revA_PCB_A-B_Paste.gbp
smartcube_revA_PCB_A-B_Silkscreen.gbo
smartcube_revA_PCB_A-Edge_Cuts.gm1
smartcube_revA_PCB_A-F_Cu.gtl
smartcube_revA_PCB_A-F_Mask.gts
smartcube_revA_PCB_A-F_Paste.gtp
smartcube_revA_PCB_A-F_Silkscreen.gto
smartcube_revA_PCB_A-In1_Cu.g1
smartcube_revA_PCB_A-In2_Cu.g2
smartcube_revA_PCB_A-In3_Cu.g3
smartcube_revA_PCB_A-In4_Cu.g4
smartcube_revA_PCB_A-PTH-drl.gbr
smartcube_revA_PCB_A-job.gbrjob
```

---

## JLCPCB Upload Steps

### Step 1: Go to JLCPCB.com
- Log in to your account
- Click "Add Gerber"

### Step 2: Upload Gerber Files
- Select all 16 gerber files from `PCB_A_production/Gerber/`
- Wait for preview to load

### Step 3: Upload BOM
- In BOM section, upload `JLCPCB_BOM_populated.csv`
- JLCPCB will parse the Designator, Footprint, Quantity, Value, MPN columns
- Check for any import errors

### Step 4: Upload Pick & Place
- In "Place" or "Pick & Place" section
- Upload `JLCPCB_CPL.csv`
- Verify component preview shows all parts in correct positions

### Step 5: Review Preview
- Verify board outline matches expected shape (~150x150mm)
- Check components appear correctly on top and bottom
- Look for any red warnings or errors

### Step 6: Request Assembly Quote
- Select "Turnkey Service" or "SMT Assembly"
- Review component list for any unsupported parts
- Note any parts marked as "component not found" (6 items)

### Step 7: Provide Missing LCSC Parts (if needed)
- For components marked as missing/unavailable:
  - U4: nRF52832-QFxx → Try LCSC C1944949
  - U5: BMI270 → Lookup on LCSC
  - X1, Y1: Crystals → Lookup equivalents
  - J2, J4-J7: Custom connectors → May not be available (note for hand assembly)

---

## Before Upload - Verification

- [ ] BOM file has all 30 rows (plus header)
- [ ] CPL file has 28 rows (plus header)
- [ ] All gerber files are .gbr or .gbrjob format
- [ ] Opened PCB preview shows correct board shape
- [ ] Components visible on correct layers (Top/Bottom)
- [ ] No coordinate values seem obviously wrong (all 100-200 range)
- [ ] Rotation values in -180 to +180 range

---

## Expected Issues & Fixes

### Issue: "Component not found for U4, U5, etc."
**Fix:** 
- Keep LCSC field empty
- JLCPCB will notify during quote
- Manual placement of ICs still possible

### Issue: "Custom connector J2 not available"
**Fix:**
- Note in special instructions
- Plan to hand-solder debug connector
- Custom edge connectors may need manual assembly

### Issue: "Invalid coordinates for component XXX"
**Fix:**
- Count components with bad coordinates
- If isolated: update manually and re-upload
- If widespread: verify board origin and dimensions

### Issue: "Pick & Place file rejected"
**Fix:**
- Verify CSV format: Designator,X,Y,Rotation,Layer
- Check all rotations are numeric
- Verify Layer is exactly "Top" or "Bottom" (case matters)

---

## Quick Uploads (After First Success)

For **PCB_B** and **FLEX** boards, use same process:
1. Upload same 3 file types (BOM, CPL, Gerbers)
2. Use same JLCPCB project or create separate projects
3. Repeat verification steps

---

## File Manifest

**PCB_A Production Folder Contents:**
```
PCBA/PCB_A_production/
├── JLCPCB_BOM_populated.csv           ← Upload to BOM section
├── JLCPCB_CPL.csv                     ← Upload to Pick & Place section
├── Gerber/
│   ├── smartcube_revA_PCB_A-*.gbl     ← Upload all gerber files
│   ├── smartcube_revA_PCB_A-*.gbr
│   └── ... (15 files total)
├── Position/
└── PRODUCTION_GUIDE.md                (Reference only)
```

---

## Ready to Order

After basic verification on JLCPCB preview:
1. Note any component substitutions JLCPCB suggests
2. Accept assembly quote
3. Provide shipping address
4. Proceed to payment

---

## Support

**JLCPCB Typical Support:**
- Live chat: Available during business hours
- Email: support@jlcpcb.com
- FAQ: https://jlcpcb.com/help
- Component library: https://jlcpcb.com/parts

**Common JLCPCB Requirements:**
- Minimum order: 5 pieces per board
- Lead time: 1-3 days assembly + 3-5 days shipping
- Assembly surcharge: Typically $2-5 per board
- Complex components may have additional fees

---

**Status:** ✅ All files ready to upload
**Next Action:** Go to JLCPCB.com and upload the 3 file types above
**Estimated Time to Order:** 10-15 minutes
