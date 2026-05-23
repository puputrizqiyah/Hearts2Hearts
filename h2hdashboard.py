import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
from wordcloud import WordCloud, STOPWORDS
import re
import base64

# ==================================================
# PAGE CONFIG
# ==================================================
# ==================================================
# BACKGROUND FUNCTION
# ==================================================

def add_bg_from_local(image_file):

    with open(image_file, "rb") as image:

        encoded = base64.b64encode(
            image.read()
        ).decode()

    st.markdown(
        f"""

        <style>

        .stApp {{

            background-image:

                linear-gradient(
                    rgba(15, 23, 42, 0.88),
                    rgba(15, 23, 42, 0.88)
                ),

                url("data:image/png;base64,{encoded}");

            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}

        </style>

        """,

        unsafe_allow_html=True
    )

st.set_page_config(
    page_title="Hearts2Hearts Social Media Analytics",
    layout="wide",
    page_icon="h2h.jpg"
)

add_bg_from_local("h2hgrupfoto.jpeg")

st.markdown("""
<style>

html, body, [class*="css"]  {
    background-color: #0F172A;
    color: white;
}

.stMetric {
    background: linear-gradient(
        145deg,
        rgba(30,41,59,0.95),
        rgba(15,23,42,0.95)
    );

    border: 1px solid rgba(255,255,255,0.08);

    padding: 22px;
    border-radius: 22px;
}

/* KPI LABEL */
[data-testid="stMetricLabel"] {
    justify-content: flex-start;
}

/* KPI VALUE */
[data-testid="stMetricValue"] {
    justify-content: flex-start;
    text-align: left;
}

/* KPI TEXT */
[data-testid="stMetricValue"] > div {
    text-align: left;
    width: 100%;
}

/* TITLE */
h1, h2, h3 {
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# LOAD DATA
# ==================================================

ig = pd.read_excel(
    "hearts2hearts_instagram-post-scraper_2026-05-11_07-15-26-109.xlsx"
)

tt = pd.read_excel(
    "hearts2hearts_tiktok-profile-scraper_2026-05-11_07-51-12-171.xlsx"
)

yt = pd.read_excel(
    "hearts2hearts_youtube_video_full_data_utf8.xlsx"
)

# ==================================================
# CLEANING
# ==================================================

# Instagram
ig['timestamp'] = pd.to_datetime(
    ig['timestamp'],
    errors='coerce'
)

ig['likesCount'] = pd.to_numeric(
    ig['likesCount'],
    errors='coerce'
).fillna(0)

ig['commentsCount'] = pd.to_numeric(
    ig['commentsCount'],
    errors='coerce'
).fillna(0)

ig['engagement'] = (
    ig['likesCount'] +
    ig['commentsCount']
)

# TikTok
tt['createTimeISO'] = pd.to_datetime(
    tt['createTimeISO'],
    errors='coerce'
)

tt['diggCount'] = pd.to_numeric(
    tt['diggCount'],
    errors='coerce'
).fillna(0)

tt['shareCount'] = pd.to_numeric(
    tt['shareCount'],
    errors='coerce'
).fillna(0)

tt['commentCount'] = pd.to_numeric(
    tt['commentCount'],
    errors='coerce'
).fillna(0)

tt['playCount'] = pd.to_numeric(
    tt['playCount'],
    errors='coerce'
).fillna(0)

tt['videoMeta.duration'] = pd.to_numeric(
    tt['videoMeta.duration'],
    errors='coerce'
).fillna(0)

tt['engagement'] = (
    tt['diggCount'] +
    tt['shareCount'] +
    tt['commentCount']
)

# YouTube
yt['upload_date'] = pd.to_datetime(
    yt['upload_date'],
    errors='coerce'
)

yt['views'] = pd.to_numeric(
    yt['views'],
    errors='coerce'
).fillna(0)

yt['likes'] = pd.to_numeric(
    yt['likes'],
    errors='coerce'
).fillna(0)

yt['comments'] = pd.to_numeric(
    yt['comments'],
    errors='coerce'
).fillna(0)

yt['engagement'] = (
    yt['likes'] +
    yt['comments']
)

# ==================================================
# TITLE
# ==================================================

st.markdown(
    """
    <h1 style='text-align: center; color: white;'>
        Hearts2Hearts Social Media Analytics Dashboard
    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <p style='text-align: center; color: #CBD5E1; font-size:18px;'>
        Hearts2Hearts is a South Korean girl group formed by SM Entertainment.
        The group consists of eight members: Carmen, Jiwoo, Yuha, Stella,
        Juun, A-na, Ian, and Ye-on.
        They debuted on February 24, 2025.
        This dashboard analyzes Hearts2Hearts' social media engagement
        across Instagram, TikTok, and YouTube as per 11 May 2026.
    </p>
    """,
    unsafe_allow_html=True
)

# ==================================================
# KPI SECTION
# ==================================================

st.header("Executive Summary")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Instagram Engagement",
        f"{int(ig['engagement'].sum()):,}"
    )

with col2:
    st.metric(
        "Total TikTok Engagement",
        f"{int(tt['engagement'].sum()):,}"
    )

with col3:
    st.metric(
        "Total YouTube Engagement",
        f"{int(yt['engagement'].sum()):,}"
    )

with col4:

    total_engagement = (
        ig['engagement'].sum() +
        tt['engagement'].sum() +
        yt['engagement'].sum()
    )

    st.metric(
        "Total Engagement All Platform",
        f"{int(total_engagement):,}"
    )

# ==================================================
# PLATFORM PERFORMANCE BREAKDOWN
# ==================================================

st.header("Platform Engagement Breakdown")

# Create dataframe

platform_breakdown = pd.DataFrame({

    'Platform': [
        'Instagram',
        'TikTok',
        'YouTube'
    ],

    'Likes': [
        ig['likesCount'].sum(),
        tt['diggCount'].sum(),
        yt['likes'].sum()
    ],

    'Comments': [
        ig['commentsCount'].sum(),
        tt['commentCount'].sum(),
        yt['comments'].sum()
    ],

    'Shares': [
        0,
        tt['shareCount'].sum(),
        0
    ]
})

# Melt dataframe

platform_melted = platform_breakdown.melt(
    id_vars='Platform',
    var_name='Metric',
    value_name='Value'
)

# Create stacked bar chart

fig = px.bar(

    platform_melted,

    x='Value',
    y='Platform',

    color='Metric',

    orientation='h',

    text='Value',

    color_discrete_map={
        'Likes': '#EC4899',
        'Comments': '#8B5CF6',
        'Shares': '#38BDF8'
    }

)

# Layout

fig.update_layout(

    barmode='stack',

    paper_bgcolor='#0F172A',
    plot_bgcolor='#0F172A',

    font_color='white',

    height=550,

    title={
        'text': 'Engagement Components Across Platforms',
        'x': 0.5,
        'xanchor': 'center'
    },

    xaxis_title='Total Interaction',
    yaxis_title='',

    legend_title='',

)

# Text formatting

fig.update_traces(

    texttemplate='%{text:.2s}',
    textposition='inside'

)

# Display chart

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==================================================
# INSIGHT SECTION
# ==================================================

st.info(
    """
    • Instagram and TikTok dominate overall engagement, primarily driven by high audience interaction through likes and shares.    
    • TikTok shows the strongest virality effect due to its share-oriented content behavior.
    """
)

st.warning(
    """
    • YouTube engagement appears significantly lower because this analysis only includes long-form videos.    
    • YouTube Shorts were not included in the dataset, even though short-form content generally contributes the highest engagement and reach performance on YouTube.
    """
)

# ==================================================
# ENGAGEMENT TREND
# ==================================================

st.header("Instagram Engagement Trend")

ig_trend = (
    ig.groupby(
        ig['timestamp'].dt.date
    )['engagement']
    .sum()
    .reset_index()
)

fig4 = px.line(
    ig_trend,
    x='timestamp',
    y='engagement'
)

fig4.update_traces(
    line=dict(
        color='#EC4899',
        width=4
    )
)

fig4.update_layout(
    showlegend=False,
    paper_bgcolor='#0F172A',
    plot_bgcolor='#0F172A',
    font_color='white',
    height=500
)

st.plotly_chart(
    fig4,
    use_container_width=True
)
# ==================================================
# BEST UPLOAD TIME
# ==================================================

st.header("Best Upload Time on Instagram")

# Extract upload hour & day
ig['hour'] = ig['timestamp'].dt.hour
ig['day'] = ig['timestamp'].dt.day_name()

# Reorder days
days_order = [
    'Monday',
    'Tuesday',
    'Wednesday',
    'Thursday',
    'Friday',
    'Saturday',
    'Sunday'
]

ig['day'] = pd.Categorical(
    ig['day'],
    categories=days_order,
    ordered=True
)

# Create heatmap data
heatmap_data = ig.pivot_table(
    values='engagement',
    index='day',
    columns='hour',
    aggfunc='mean'
)

# Fill missing values
heatmap_data = heatmap_data.fillna(0)

# Create heatmap
fig3 = px.imshow(
    heatmap_data,

    color_continuous_scale=[
        '#1E293B',
        '#EC4899',
        '#8B5CF6'
    ],

    aspect='auto',

    text_auto='.0f'
)

# Layout customization
fig3.update_layout(

    paper_bgcolor='#0F172A',
    plot_bgcolor='#0F172A',

    font_color='white',

    height=550,

    title={
        'text': 'Instagram Engagement Heatmap',
        'x': 0.5,
        'xanchor': 'center'
    },

    xaxis_title='Upload Hour',
    yaxis_title='',

    coloraxis_colorbar=dict(
        title='Engagement'
    )
)

# Hover customization
fig3.update_traces(

    hovertemplate=
    '<b>Day:</b> %{y}<br>' +
    '<b>Hour:</b> %{x}:00<br>' +
    '<b>Avg Engagement:</b> %{z:.0f}<extra></extra>'
)

# Show chart
st.plotly_chart(
    fig3,
    use_container_width=True
)

# ==================================================
# BEST TIME INSIGHT
# ==================================================

best_day = (
    ig.groupby('day')['engagement']
    .mean()
    .idxmax()
)

best_hour = (
    ig.groupby('hour')['engagement']
    .mean()
    .idxmax()
)

st.info(
    f"""
    Highest average Instagram engagement occurs on 
    {best_day} around {best_hour}:00.
    This indicates that audience activity tends to peak 
    during this upload window.
    """
)
# ==================================================
# TIKTOK BEST UPLOAD TIME
# ==================================================

st.header("TikTok Best Upload Time")

# Extract hour & day

tt['hour'] = tt['createTimeISO'].dt.hour
tt['day'] = tt['createTimeISO'].dt.day_name()

# Reorder days

days_order = [
    'Monday',
    'Tuesday',
    'Wednesday',
    'Thursday',
    'Friday',
    'Saturday',
    'Sunday'
]

tt['day'] = pd.Categorical(
    tt['day'],
    categories=days_order,
    ordered=True
)

# Create heatmap data

tiktok_heatmap = tt.pivot_table(
    values='engagement',
    index='day',
    columns='hour',
    aggfunc='mean'
)

# Fill missing values

tiktok_heatmap = tiktok_heatmap.fillna(0)

# Create heatmap

fig_tiktok = px.imshow(

    tiktok_heatmap,

    color_continuous_scale=[
        '#0F172A',
        '#8B5CF6',
        '#EC4899'
    ],

    aspect='auto',

    text_auto='.0f'
)

# Layout customization

fig_tiktok.update_layout(

    paper_bgcolor='#0F172A',
    plot_bgcolor='#0F172A',

    font_color='white',

    height=550,

    title={
        'text': 'TikTok Engagement Heatmap',
        'x': 0.5,
        'xanchor': 'center'
    },

    xaxis_title='Upload Hour',
    yaxis_title='',

    coloraxis_colorbar=dict(
        title='Engagement'
    )
)

# Hover customization

fig_tiktok.update_traces(

    hovertemplate=
    '<b>Day:</b> %{y}<br>' +
    '<b>Hour:</b> %{x}:00<br>' +
    '<b>Avg Engagement:</b> %{z:.0f}<extra></extra>'
)

# Display chart

st.plotly_chart(
    fig_tiktok,
    use_container_width=True
)

# ==================================================
# TIKTOK INSIGHT
# ==================================================

best_tiktok_day = (
    tt.groupby('day')['engagement']
    .mean()
    .idxmax()
)

best_tiktok_hour = (
    tt.groupby('hour')['engagement']
    .mean()
    .idxmax()
)

st.info(
    f"""
    Highest TikTok engagement occurs on 
    {best_tiktok_day} around {best_tiktok_hour}:00.
    This suggests that TikTok audience activity 
    peaks during this upload window.
    """
)
# ==================================================
# WORD CLOUD
# ==================================================

st.header("Most Frequent Keywords")

# SAFE TEXT EXTRACTION

ig_text = (
    ig['caption']
    .fillna('')
    .astype(str)
)

tt_text = (
    tt['text']
    .fillna('')
    .astype(str)
)

yt_text = (
    yt['caption']
    .fillna('')
    .astype(str)
)

# COMBINE

all_text = (
    " ".join(ig_text) + " " +
    " ".join(tt_text) + " " +
    " ".join(yt_text)
)

# CLEAN TEXT

all_text = re.sub(
    r'http\\S+',
    '',
    all_text
)

all_text = re.sub(
    r'[^A-Za-z ]',
    '',
    all_text
)

# STOPWORDS

stopwords = set(STOPWORDS)

custom_stopwords = {
    'official',
    'video',
    'shorts',
    'https',
    'com',
    'www'
}

stopwords.update(custom_stopwords)

# WORDCLOUD

wordcloud = WordCloud(
    width=1200,
    height=500,
    background_color='#0F172A',
    colormap='RdPu',
    stopwords=stopwords,
    max_words=100
).generate(all_text)

fig5, ax = plt.subplots(
    figsize=(15, 6)
)

ax.imshow(
    wordcloud,
    interpolation='bilinear'
)

ax.axis('off')

fig5.patch.set_facecolor('#0F172A')

st.pyplot(fig5)

# ==================================================
# CAPTION LENGTH ANALYSIS
# ==================================================

st.header("Caption Length vs Engagement")

ig['caption_length'] = (
    ig['caption']
    .fillna('')
    .astype(str)
    .apply(len)
)

fig6 = px.scatter(
    ig,
    x='caption_length',
    y='engagement',
    color='engagement',
    color_continuous_scale='PuRd'
)

fig6.update_layout(
    showlegend=False,
    paper_bgcolor='#0F172A',
    plot_bgcolor='#0F172A',
    font_color='white',
    height=500
)

st.plotly_chart(
    fig6,
    use_container_width=True
)

# ==================================================
# AI INSIGHTS
# ==================================================

st.header("Dashboard Insights Summary")

# Create hour column safely
ig['hour'] = ig['timestamp'].dt.hour

best_hour = (
    ig.groupby('hour')['engagement']
    .mean()
    .idxmax()
)

short_video = tt[
    tt['videoMeta.duration'] < 20
]['engagement'].mean()

long_video = tt[
    tt['videoMeta.duration'] >= 20
]['engagement'].mean()

st.info(
    f"""
    Instagram posts uploaded around 
    {best_hour}:00 generated the highest engagement.
    """
)

if short_video > long_video:

    st.info(
        """
        TikTok short-form videos under 20 seconds 
        performed better than longer videos.
        """
    )

else:

    st.info(
        """
        Longer TikTok videos generated stronger engagement.
        """
    )

st.info(
    """
    TikTok contributes the largest virality amplification 
    among all platforms.
    """
)
st.info(
    """
     Platform characteristics:

    • Instagram → strongest fan interaction quality    
    • TikTok → strongest virality amplification    
    • YouTube → strongest long-form content retention
    """
)
