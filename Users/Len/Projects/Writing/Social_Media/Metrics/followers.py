import json

# Read and clean file
try:
    with open('followers.js', 'r', encoding='utf-8') as f:
        content = f.read()
        # Remove JavaScript prefix
        json_content = content.replace('window.YTD.follower.part0 = ', '')
        data = json.loads(json_content)
except Exception as e:
    print(f"Error reading/parsing followers.js: {e}")
    exit(1)

# Write to CSV
with open('followers.csv', 'w', encoding='utf-8') as f:
    f.write('accountId,username,userLink\n')
    for item in data:
        try:
            follower = item.get('follower', {})
            account_id = follower.get('accountId', '')
            user_link = follower.get('userLink', '')
            # Use account ID as username if userLink is missing
            username = user_link.split('user_id=')[-1] if user_link and 'user_id=' in user_link else account_id
            if account_id:
                f.write(f"{account_id},{username},{user_link}\n")
        except Exception as e:
            print(f"Error processing follower: {e}")

# Summarize
print(f"Extracted {len(data)} followers. Sample:")
for item in data[:5]:
    follower = item.get('follower', {})
    account_id = follower.get('accountId', '')
    user_link = follower.get('userLink', '')
    username = user_link.split('user_id=')[-1] if user_link and 'user_id=' in user_link else 'N/A'
    print(f"ID: {account_id}, Username: {username}, Link: {user_link}")
