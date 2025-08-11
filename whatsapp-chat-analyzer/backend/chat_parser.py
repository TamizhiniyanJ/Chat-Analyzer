import re
from datetime import datetime

def parse_chat(text):
    pattern = r'(\d{1,2}/\d{1,2}/\d{2,4}), (\d{1,2}:\d{2}) - (.*?): (.*)'
    lines = text.split('\n')
    messages = []

    for line in lines:
        match = re.match(pattern, line)
        if match:
            date, time, sender, message = match.groups()
            dt = None
            # Try both formats: %y (2-digit year), then %Y (4-digit year)
            for fmt in ('%d/%m/%y %H:%M', '%d/%m/%Y %H:%M'):
                try:
                    dt = datetime.strptime(f"{date} {time}", fmt)
                    break
                except ValueError:
                    continue

            if not dt:
                print(f"[Parse Error] Skipping line: {line}")
                continue

            messages.append({
                'datetime': dt,
                'sender': sender,
                'message': message
            })

    return messages
