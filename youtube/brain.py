from datetime import datetime, timezone

def views_per_hour(published_at, view_count):
    pub_time = datetime.fromisoformat(published_at.replace('Z', '+00:00'))
    now = datetime.now(timezone.utc)
    hours_elaped = (now - pub_time).total_seconds/3600
    safeguard_hours = max(hours_elaped, 0.01)
    result =round(view_count/safeguard_hours, 2)

    return result

def narrative_engine(title, duration_seconds):
    structure_score = 100

    if len(title) > 60:
        structure_score -= 30
    hook_words = ['why', 'she', 'love', 'he', 'cry']
    trigger = any(word in title.lower() for word in hook_words)
    if trigger:
        structure_score -= 15

    if duration_seconds < 60:
        video_format = "Short"
    elif duration_seconds >= 61  and duration_seconds <= 240:
        video_format = "Mid-Form-Trap"
    else:
        video_format = "Long-Form"
    
    return {
        "structure_score":max(structure_score, 0),
        "video_format":video_format
    }

def benchmark_engine(vph, channel_base_vph):
    safe_channel_base_vph = max(channel_base_vph, 0.01)
    virality_coefficient = vph/safe_channel_base_vph
    virality  = round(virality_coefficient, 2)
    return virality

def engagement_engine(like, views,comment):
    if views == 0:
        return 0
    engagement_per = ((like + comment)/views) * 100
    engagement_rate = round(engagement_per, 2)
    return engagement_rate

def scoring_engine(views_per_hour, narrative_engine, benchmark_engine, engagement_engine):
    velocity_point = min((views_per_hour/200)*25,25)
    narrative_point = min((narrative_engine/100)*20, 20)
    engagement_point = min((engagement_engine/10)*20, 20)

    if benchmark_engine >= 3.0:
        virality_point = 35
    elif 1.0 <= benchmark_engine <3.0:
        virality_point = 20
    else:
        virality_point = 10

    total_score = round(virality_point + narrative_point + engagement_point + velocity_point)
    return total_score
    

    

