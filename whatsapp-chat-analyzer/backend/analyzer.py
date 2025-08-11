from collections import Counter, defaultdict
from datetime import datetime
import re
import emoji

# Basic list of stop words for filtering common words
STOP_WORDS = set([
    "the", "and", "you", "for", "are", "but", "not", "your", "this",
    "with", "have", "that", "was", "from", "they", "what", "when", "where", 
    "how", "can", "all", "get", "our", "just", "will", "has", "been", "had", 
    "too", "out", "any", "now", "got", "did", "why", "yes", "then", "some"
])

def analyze_chat(messages):
    user_msg_count = Counter()
    word_count = 0
    media_count = 0
    emoji_count = Counter()
    link_count = 0
    word_freq = Counter()
    daily_counts = defaultdict(int)
    monthly_counts = defaultdict(int)

    for msg in messages:
        user = msg['sender']
        text = msg['message']
        date_obj = msg['datetime']

        # Count user messages
        user_msg_count[user] += 1

        # Count words
        words = text.split()
        word_count += len(words)

        # Media check
        if '<Media omitted>' in text or 'media omitted' in text.lower():
            media_count += 1

        # Emoji check
        for char in text:
            if emoji.is_emoji(char):
                emoji_count[char] += 1

        # Link check
        if "http://" in text or "https://" in text:
            link_count += 1

        # Word frequency analysis (excluding stop words)
        for word in re.findall(r'\b\w+\b', text.lower()):
            if word not in STOP_WORDS and len(word) > 2:
                word_freq[word] += 1

        # Daily and Monthly activity
        daily_str = date_obj.strftime('%Y-%m-%d')
        monthly_str = date_obj.strftime('%Y-%m')
        daily_counts[daily_str] += 1
        monthly_counts[monthly_str] += 1

    # Determine the most active user(s)
    max_msgs = max(user_msg_count.values()) if user_msg_count else 0
    busy_users = [user for user, count in user_msg_count.items() if count == max_msgs]

    return {
        "total_messages": len(messages),
        "total_words": word_count,
        "media_messages": media_count,
        "link_count": link_count,
        "user_messages": dict(user_msg_count),
        "emojis": emoji_count.most_common(10),
        "common_words": word_freq.most_common(15),
        "daily_timeline": dict(daily_counts),
        "monthly_timeline": dict(monthly_counts),
        "busy_users": busy_users,
        "max_msg_count": max_msgs
    }
