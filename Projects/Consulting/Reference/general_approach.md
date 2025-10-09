# General Approach to Clients

**Source:** Computer Work 2025 (Dropbox Paper)  
**Last Updated:** 2025-10-09

---

## Remote Support

**Best Practice:** Use Google Remote Desktop in combination with a Gmail account and browser plugins/history in sync.

### Useful Commands

**Stop update icon showing:**
```bash
defaults write com.apple.systempreferences AttentionPrefBundleIDs 0 && killall Dock
```

**To restore (show 1 update):**
```bash
defaults write com.apple.systempreferences AttentionPrefBundleIDs 1 && killall Dock
```

---

## Online Service Migration

### Key Principles

1. **1Password is a MUST** - Can integrate with preferred browser
2. **Browser Choice:** Brave (with 1Password integration)
3. **Proactive Communication:** Send email follow-ups a couple of weeks ahead of due dates
   - Mention security updates have been released
   - Note they can wait until the scheduled update date
   - This keeps updates on their mind ahead of your contact

### Security Communication

**Keep clients informed about:**
- Major security scandals
- Better software options for managing online services
- Risks they may face online
- Proactive security measures

---

## Best Practices

- **Timing:** Contact clients ahead of scheduled maintenance
- **Education:** Help clients understand security without overwhelming them
- **Tools:** Standardize on 1Password + preferred browser
- **Remote Access:** Google Remote Desktop as primary method
- **Documentation:** Keep detailed notes of all configurations

---

**Related Documents:**
- Client profiles (individual folders)
- Work logs (session records)
- Reference materials (client-specific)
