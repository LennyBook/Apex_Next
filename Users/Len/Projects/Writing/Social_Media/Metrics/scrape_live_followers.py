import csv
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException, StaleElementReferenceException

# Setup Chrome driver
options = Options()
options.headless = False
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--disable-gpu')
options.add_argument('--window-size=1280,800')
options.add_argument('--incognito')

def init_driver():
    try:
        return webdriver.Chrome(options=options)
    except WebDriverException as e:
        print(f"Failed to initialize ChromeDriver: {e}")
        exit(1)

driver = init_driver()

# Output CSV
with open('live_followers_metrics.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['accountId', 'screenName', 'created_at', 'posts', 'followers', 'following', 'bio', 'location', 'verified', 'recent_post', 'profile_picture', 'userLink', 'real_or_bot'])

    # Login to X
    print("Opening login page. You have 60 seconds to log in. DO NOT CLOSE THE BROWSER!")
    driver.get('https://x.com/login')
    time.sleep(60)
    try:
        WebDriverWait(driver, 30).until(EC.url_contains('home'))
        print("Home page loaded")
    except TimeoutException:
        print("Failed to load home page. Ensure logged in.")
        driver.quit()
        exit(1)

    # Scrape followers
    print("Navigating to https://x.com/LenKGillespie/followers...")
    driver.get('https://x.com/LenKGillespie/followers')
    try:
        WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="cellInnerDiv"]')))
        
        # Scroll to load followers
        followers = []
        seen_usernames = set()
        retries = 3
        for _ in range(12):  # Increased to 12 scrolls
            for attempt in range(retries):
                try:
                    follower_elements = driver.find_elements(By.CSS_SELECTOR, '[data-testid="UserCell"] a[role="link"] span')
                    for elem in follower_elements:
                        try:
                            username = elem.text.replace('@', '')
                            if username and username not in seen_usernames:
                                seen_usernames.add(username)
                                profile_url = f"https://x.com/{username}"
                                driver.get(profile_url)
                                try:
                                    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="UserName"]')))
                                    user_link = driver.current_url
                                    account_id = user_link.split('/')[-1] if user_link else 'N/A'
                                    followers.append({
                                        'accountId': account_id,
                                        'screenName': username,
                                        'userLink': f"https://x.com/intent/user?screen_name={username}"
                                    })
                                except TimeoutException:
                                    print(f"Skipping {username}: Profile inaccessible")
                                driver.get('https://x.com/LenKGillespie/followers')
                                WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="cellInnerDiv"]')))
                        except StaleElementReferenceException:
                            print("Stale element detected, re-fetching...")
                            continue
                    break  # Exit retry loop if successful
                except TimeoutException:
                    print(f"Retry {attempt + 1}/{retries} failed, retrying...")
                    time.sleep(2)
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(5)
        print(f"Found {len(followers)} followers")

    except TimeoutException as e:
        print(f"Failed to load followers page: {e}")
        driver.quit()
        exit(1)

    # Process each follower
    for follower in followers[:20]:
        account_id = follower['accountId']
        screen_name = follower['screenName']
        user_link = follower['userLink']
        profile_url = f"https://x.com/{screen_name}"

        try:
            driver.get(profile_url)
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="UserName"]')))

            # Extract metrics
            try:
                screen_name = driver.find_element(By.CSS_SELECTOR, '[data-testid="UserName"] .r-1vr29t4').text.replace('@', '')
            except NoSuchElementException:
                screen_name = follower['screenName']
            try:
                bio = driver.find_element(By.CSS_SELECTOR, '[data-testid="UserDescription"]').text
            except NoSuchElementException:
                bio = ''
            try:
                created_at = driver.find_element(By.CSS_SELECTOR, '[data-testid="UserJoinDate"] span').text.replace('Joined ', '')
            except NoSuchElementException:
                created_at = 'N/A'
            try:
                location = driver.find_element(By.CSS_SELECTOR, '[data-testid="UserLocation"]').text
            except NoSuchElementException:
                location = 'N/A'
            try:
                verified = 'Yes' if driver.find_elements(By.CSS_SELECTOR, '[data-testid="UserName"] svg[aria-label="Verified account"]') else 'No'
            except NoSuchElementException:
                verified = 'No'
            try:
                stats = driver.find_elements(By.CSS_SELECTOR, 'div[role="group"] a[role="link"]')
                posts = stats[0].text.split()[0] if stats and 'Posts' in stats[0].text else '0'
                followers_count = stats[1].text.split()[0] if len(stats) > 1 and 'Followers' in stats[1].text else '0'
                following_count = stats[2].text.split()[0] if len(stats) > 2 and 'Following' in stats[2].text else '0'
            except (NoSuchElementException, IndexError):
                posts = followers_count = following_count = '0'
            try:
                recent_post = driver.find_element(By.CSS_SELECTOR, '[data-testid="tweetText"]').text[:100] if driver.find_elements(By.CSS_SELECTOR, '[data-testid="tweetText"]') else 'N/A'
            except NoSuchElementException:
                recent_post = 'N/A'
            try:
                profile_pic = 'Custom' if driver.find_element(By.CSS_SELECTOR, '[data-testid="UserProfileHeader_Items"] img').get_attribute('src') else 'Default'
            except NoSuchElementException:
                profile_pic = 'Default'

            # Bot detection
            is_bot = False
            bot_indicators = []
            if '2025' in created_at:
                bot_indicators.append('recent_creation')
            if posts.replace('K', '000').replace('M', '000000').isdigit() and int(posts.replace('K', '000').replace('M', '000000')) < 50:
                bot_indicators.append('low_posts')
            if followers_count.replace('K', '000').replace('M', '000000').isdigit() and following_count.replace('K', '000').replace('M', '000000').isdigit() and int(followers_count.replace('K', '000').replace('M', '000000')) > 0:
                ratio = int(following_count.replace('K', '000').replace('M', '000000')) / int(followers_count.replace('K', '000').replace('M', '000000'))
                if ratio > 5:
                    bot_indicators.append('high_following_ratio')
            if any(term in bio.lower() for term in ['nft', 'crypto', 'giveaway', 'follow back', 'elon', 'musk', 'spacex', 'tesla', 'parody', 'fanpage']):
                bot_indicators.append('spammy_bio')
            if location == 'N/A':
                bot_indicators.append('no_location')
            if profile_pic == 'Default':
                bot_indicators.append('default_profile_pic')
            if any(term in recent_post.lower() for term in ['nft', 'crypto', 'giveaway', 'investment']):
                bot_indicators.append('spammy_post')
            is_bot = len(bot_indicators) >= 2  # Raised threshold
            real_or_bot = 'Bot' if is_bot else 'Real'

            writer.writerow([account_id, screen_name, created_at, posts, followers_count, following_count, bio, location, verified, recent_post, profile_pic, user_link, real_or_bot])
            print(f"Processed {screen_name}: {real_or_bot}")

            time.sleep(2)
        except (TimeoutException, NoSuchElementException, WebDriverException) as e:
            print(f"Error processing {account_id}: {str(e)}")
            writer.writerow([account_id, screen_name, 'N/A', '0', '0', '0', 'N/A', 'N/A', 'No', 'N/A', 'Default', user_link, 'Unknown'])
            time.sleep(2)

# Cleanup
driver.quit()
print("Finished processing followers")
