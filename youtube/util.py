def extract_video_id(url):
    if "shorts/" in url:
        return url.split("shorts/")[1].split('?')[0]
    elif "v=" in url:
        return url.split("v=")[1].split('&')[0]
    
    return None


def analyze_video(title, description, views):
    description = description or ""
    title = title or ""
    views = int(views)
    hook_score = 0
    engagement_score = 0
    viral_score = 0

    top_word = [
        'secret',
        'shocking',
        'amazing',
        'viral',
        'truth',
        'crazy',
        'warning',
        'fails',
    ]

    for word in top_word:
        

        if word.lower() in title.lower():
            hook_score += 30
        
    if "#" in description:
            engagement_score += 15

    if views > 100000:
            viral_score += 30
    elif views > 10000:
            viral_score += 15
        
    
    return {
        
        "hook_score":min(hook_score, 100),
        "engagement_score": min(engagement_score, 100),
        "viral_score": min(viral_score, 100),
        }
    

