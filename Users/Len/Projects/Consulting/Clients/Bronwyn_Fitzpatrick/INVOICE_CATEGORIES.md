# Invoice Categories Reference

**Purpose:** Generic categories for invoice line items (not detailed task descriptions)

## Standard Categories

Based on actual invoices sent to Bronwyn:

### Primary Categories:
- **End-user Support** - General assistance and troubleshooting
- **Training** - Teaching and skill development
- **Testing** - Verifying systems and functionality
- **Systems configuration** - Setup and optimization
- **Security configuration** - Security setup and hardening
- **Data/File Setup** - File organization and data management

### Additional Categories (Use as Needed):
- **Software updates** - Installing and configuring updates
- **Health tracking setup** - Blood pressure, medical records
- **Banking and security** - 1Password, online banking, payments
- **Communications** - Email, SMS, contacts management
- **Device setup** - iPhone, iPad, Mac configuration
- **Accessibility** - Hover text, keyboard, display settings
- **Remote support** - Off-session assistance
- **Documentation** - Creating guides and references
- **Wellness** - Yoga sessions, relaxation techniques

## Invoice Line Item Format

**Single line per session (or combined sessions):**

```
DD/MM/YYYY: Category1. Category2. Category3. [Add others as needed] (X.X hours)
```

**Examples:**

**Single session:**
```
03/10/2025: End-user Support. Testing. Training. Systems configuration. (6.75 hours)
```

**Multiple sessions on same invoice (separate line items):**
```
06/10/2025: End-user Support. Testing. Training. Systems configuration. (5.25 hours)
08/10/2025: Systems configuration. Security configuration. Data/File Setup. (1.50 hours)
```

**Another example:**
```
13/10/2025: End-user Support. Training. Systems configuration. Communications. (6.75 hours)
```

## Template for Future Sessions

When adding future sessions, use this format:

```markdown
**Invoice Line Items:**
- DD/MM/YYYY: End-user Support. Training. Systems configuration. [Add other categories as needed] (X.X hours)
```

## Notes

- **Keep it generic** - Don't include specific task details
- **Use periods** - Separate categories with periods
- **Professional** - Suitable for client invoicing
- **Categories not tasks** - "Training" not "Taught how to use contacts"
- **Adequate detail** - Enough to justify hours, not excessive

## Updating After Session

After completing a session:
1. Review tasks completed
2. Select 3-5 relevant categories
3. Update invoice line item
4. Keep it professional and generic
5. Total hours should match Time + Remote

## Example Workflow

**Session tasks:**
- Fixed bank login issue
- Setup WiFi QR code
- Updated tasks file remotely
- Prepared blood pressure readings

**Invoice line item:**
```
03/10/2025: End-user Support. Testing. Systems configuration. File management. (6.75 hours)
```

**Not this:**
```
03/10/2025: Fixed bank login/payment issue, created QR code for home WiFi, reset WiFi to Fitzpatrick with combo 2.4 and 5G, fixed tasks file input issues via remote, prepped blood pressure reading for weekend (6.75 hours)
```
