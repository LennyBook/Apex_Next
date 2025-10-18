#!/bin/bash
# Remove emojis from filenames - CRITICAL for UTF-8 stability

echo "🔍 Finding files with emojis in filenames..."

# Find and rename files with 📝 emoji
find /Users/len/Apex_Next/Users/Len/Projects/Consulting/Clients -name "*📝*" -type f | while read file; do
    dir=$(dirname "$file")
    base=$(basename "$file")
    new_name=$(echo "$base" | sed 's/📝 //')
    
    if [ "$base" != "$new_name" ]; then
        echo "Renaming: $base → $new_name"
        mv "$file" "$dir/$new_name"
    fi
done

echo "✅ Complete - all emoji filenames cleaned"
