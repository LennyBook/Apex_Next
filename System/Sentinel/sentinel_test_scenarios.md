# Sentinel Test Scenarios

**Purpose:** Test scenarios for validating and expanding Sentinel's pattern detection

---

## Scenario 1: Pipe Separator Detection ✅ PASSED

**Issue:** Pipe separators (`|`) in dashboard navigation cause link checker false positives

**Test:**
1. Add pipes to dashboard files
2. Run `pattern_detector.py`
3. Verify detection and recommendation

**Result:** ✅ Detected 13 instances across 2 files, provided correct recommendation

---

## Scenario 2: Inconsistent Naming Conventions (TO TEST)

**Issue:** Files not following `Word_Word` naming convention

**Examples to Create:**
- `testfile.md` (should be `Test_File.md`)
- `MyDocument.md` (should be `My_Document.md`)
- `some-file.md` (should be `Some_File.md`)

**Expected Detection:**
- Count files not matching pattern
- List violations with recommendations
- Suggest correct names

---

## Scenario 3: Emoji Inconsistency (TO TEST)

**Issue:** Some dashboards use emoji prefixes, others don't

**Examples:**
- `📊_dashboard.md` vs `Dashboard.md`
- Inconsistent emoji usage across similar files

**Expected Detection:**
- Identify files that should have emojis but don't
- Flag emoji prefix inconsistencies
- Suggest standardization

---

## Scenario 4: Missing Purpose Statements (TO TEST)

**Issue:** Dashboard files without **Purpose:** line

**Expected Detection:**
- Scan all `*Dashboard*.md` files
- Check for `**Purpose:**` line
- Report files missing purpose
- Suggest adding purpose based on context

---

## Scenario 5: Broken Internal Links (TO TEST)

**Issue:** Links to files that don't exist (real broken links, not false positives)

**Examples:**
- `[[Non_Existent_File]]`
- `[[Old_File_That_Was_Deleted]]`

**Expected Detection:**
- Parse actual file links
- Check if target files exist
- Distinguish from false positives (display text with `|`)
- Report genuinely broken links

---

## Scenario 6: Duplicate Content Detection (TO TEST)

**Issue:** Same information in multiple files

**Expected Detection:**
- Hash file contents
- Find similar/duplicate files
- Suggest consolidation
- Flag potential redundancy

---

## Scenario 7: Stale Documentation (TO TEST)

**Issue:** Files with old "Last Updated" dates

**Expected Detection:**
- Parse `**Last Updated:**` dates
- Flag files not updated in X months
- Suggest review or archival
- Track documentation freshness

---

## Scenario 8: Task File Location Violations (TO TEST)

**Issue:** Task files in wrong locations (already flagged by validator)

**Expected Detection:**
- Files with "Task" in name not in `System/Tasks/`
- Files with task checkboxes not in task locations
- Suggest correct location

---

## How to Run Tests

### Manual Testing
```bash
# Run pattern detector
cd /Users/len/Apex_Next
python3 System/Sentinel/pattern_detector.py

# With validation output
python3 System/Sentinel/pattern_detector.py path/to/validation_output.txt
```

### Automated Testing (Future)
```bash
# Create test files
./System/Sentinel/create_test_scenarios.sh

# Run all detectors
./System/Sentinel/run_all_tests.sh

# Clean up test files
./System/Sentinel/cleanup_tests.sh
```

---

## Success Criteria

**A good Sentinel detector should:**
1. ✅ Detect the issue automatically
2. ✅ Provide clear explanation
3. ✅ Suggest actionable fix
4. ✅ Track pattern over time
5. ✅ Minimize false positives
6. ✅ Be fast (< 1 second for most checks)

---

## Next Detectors to Build

1. **Naming Convention Validator** - Check all files match `Word_Word` format
2. **Purpose Statement Checker** - Ensure dashboards have purpose
3. **Link Validator** - Smart link checking (avoid false positives)
4. **Staleness Detector** - Find outdated documentation
5. **Duplicate Finder** - Identify redundant content
