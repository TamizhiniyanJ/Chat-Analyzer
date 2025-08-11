from textblob import TextBlob
from collections import defaultdict

def categorize_message(text):
    travel_keywords = ['trip', 'travel', 'vacation', 'journey', 'flight', 'beach']
    work_keywords = ['project', 'work', 'meeting', 'deadline', 'task', 'report']
    love_keywords = ['love', 'miss', 'dear', 'heart', 'baby', 'sweet']
    fun_keywords = ['party', 'fun', 'enjoy', 'celebrate', 'dance', 'game']
    lowered = text.lower()

    if any(word in lowered for word in travel_keywords):
        return 'Travel'
    elif any(word in lowered for word in work_keywords):
        return 'Work/Project'
    elif any(word in lowered for word in love_keywords):
        return 'Affection/Relationship'
    elif any(word in lowered for word in fun_keywords):
        return 'Fun/Leisure'
    return 'Other'

def get_sentiment_summary(messages):
    from collections import defaultdict

    polarity = 0
    summary = defaultdict(int)
    topic_count = defaultdict(int)

    for msg in messages:
        text = msg['message']
        sentiment = TextBlob(text).sentiment.polarity
        polarity += sentiment

        if sentiment > 0.1:
            summary['positive'] += 1
        elif sentiment < -0.1:
            summary['negative'] += 1
        else:
            summary['neutral'] += 1

        topic = categorize_message(text)
        topic_count[topic] += 1

    avg = polarity / len(messages) if messages else 0
    mood = "Positive" if avg > 0.1 else "Negative" if avg < -0.1 else "Neutral"

    return {
        "overall_sentiment": mood,
        "avg_score": round(avg, 3),
        "sentiment_breakdown": dict(summary),
        "chat_topics": dict(topic_count)
    }
