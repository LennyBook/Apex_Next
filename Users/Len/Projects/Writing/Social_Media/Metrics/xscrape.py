import csv
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

# Read followers.csv
followers = []
with open('followers.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        followers.append(row)

# Setup Chrome driver (headless)
options = Options()
options.headless = True  # Set to False for debugging
driver = webdriver.Chrome(options=options)  # Ensure chromedriver is installed

# Output CSV
with open('followers_metrics.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['accountId', 'screenName', 'created_at', 'posts', 'followers', 'following', 'bio', 'userLink', 'real_or_bot'])

    # Login to X (replace with your credentials)
    driver.get('https://twitter.com/login')
    try:
        # Enter username
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.NAME, 'text')))
        driver.find_element(By.NAME, 'text').send_keys('your_x_username')
        driver.find_element(By.XPATH, '//span[text()="Next"]/..').click()

        # Enter password
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.NAME, 'password')))
        driver.find_element(By.NAME, 'password').send_keys('your_x_password')
        driver.find_element(By.XPATH, '//span[text()="Log in"]/..').click()

        # Wait for login to complete
        WebDriverWait(driver, 10).until(EC.url_contains('home'))
        print("Logged in successfully")
    except Exception as e:
        print(f"Login failed: {e}")
        driver.quit()
        exit(1)

    # Process each follower
    for follower in followers[:20]:  # Limit to 20 to avoid rate limits
        account_id = follower['accountId']
        user_link = follower['userLink']
        profile_url = f"https://twitter.com/i/user/{account_id}"

        try:
            driver.get(profile_url)
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'div[data-testid="UserName"]')))

            # Extract metrics
            screen_name = driver.find_element(By.CSS_SELECTOR, 'div[data-testid="UserName"]').text.split('\n')[0].replace('@', '')
            bio = driver.find_element(By.CSS_SELECTOR, 'div[data-testid="UserDescription"]').text if driver.find_elements(By.CSS_SELECTOR, 'div[data-testid="UserDescription"]') else ''
            created_at = driver.find_element(By.CSS_SELECTOR, 'span[data-testid="UserJoinDate"]').text.replace('Joined ', '') if driver.find_elements(By.CSS_SELECTOR, 'span[data-testid="UserJoinDate"]') else 'N/A'
            counts = driver.find_elements(By.CSS_SELECTOR, 'a[role="link"] span')
            posts = counts[0].text if len(counts) > 0 else '0'
            followers_count = counts[1].text if len(counts) > 1 else '0'
            following_count = counts[2].text if len(counts) > 2 else '0'

            # Bot detection
            is_bot = False
            bot_indicators = []
            if '2025' in created_at and not created_at.startswith('Jan'):  # Recent creation
                bot_indicators.append('recent_creation')
            if posts.isdigit() and int(posts) < 50:  # Low posts
                bot_indicators.append('low_posts')
            if followers_count.isdigit() and following_count.isdigit() and int(followers_count) > 0:
                ratio = int(following_count) / int(followers_count)
                if ratio > 10:  # High following-to-follower ratio
                    bot_indicators.append('high_following_ratio')
            if any(term in bio.lower() for term in ['nft', 'crypto', 'giveaway', 'follow back']):  # Spammy bio
                bot_indicators.append('spammy_bio')
            is_bot = len(bot_indicators) >= 2
            real_or_bot = 'Bot' if is_bot else 'Real'

            # Write to CSV
            writer.writerow([account_id, screen_name, created_at, posts, followers_count, following_count, bio, user_link, real_or_bot])
            print(f"Processed {screen_name}: {real_or_bot}")

            # Avoid rate limits
            time.sleep(2)

        except (TimeoutException, NoSuchElementException) as e:
            print(f"Error processing {account_id}: {e}")
            writer.writerow([account_id, 'N/A', 'N/A', '0', '0', '0', 'N/A', user_link, 'Unknown'])
            time.sleep(2)

# Cleanup
driver.quit()
print("Finished processing followers")
