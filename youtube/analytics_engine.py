from .brain import views_per_hour, narrative_engine, benchmark_engine, engagement_engine, scoring_engine

def analyzer(video_data, channel_base_vph):
    viral = views_per_hour(video_data['published_at'], video_data['view_count'])
    narrative = narrative_engine(video_data['title'], video_data['duration'])
    benchmark = benchmark_engine(viral, channel_base_vph)
    engagement = engagement_engine(video_data['like_count'], video_data['view_count'], video_data['comment_count'])
    score = scoring_engine(viral, narrative, benchmark, engagement)

    return {
        "viral": viral,
        "narrative": narrative,
        "benchmark": benchmark,
        "engagement": engagement,
        "score": score,
    }