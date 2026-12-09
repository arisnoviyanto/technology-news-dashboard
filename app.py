import streamlit as st
import pandas as pd
import feedparser
import urllib.parse
from datetime import datetime

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Technology News Dashboard",
    page_icon="📰",
    layout="wide",
)

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown(
    """
    <style>

    .main {
        padding-top: 1rem;
    }

    .title {
        font-size: 36px;
        font-weight: 700;
        color: #1E88E5;
    }

    .subtitle {
        color: gray;
        margin-bottom: 20px;
    }

    div[data-testid="metric-container"] {
        background-color: #f8f9fa;
        border: 1px solid #e5e7eb;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0px 1px 5px rgba(0,0,0,0.05);
    }

    .news-card {
        border: 1px solid #e5e7eb;
        border-radius: 12px;
        padding: 18px;
        margin-bottom: 12px;
        background-color: white;
    }

    .source {
        color: #666;
        font-size: 0.9rem;
    }

    .published {
        color: #999;
        font-size: 0.85rem;
    }

    </style>
    """,
    unsafe_allow_html=True,
)

# =====================================================
# FUNCTIONS
# =====================================================

@st.cache_data(ttl=600)
def get_google_news(keyword, language="en", country="US"):

    query = urllib.parse.quote(keyword)

    url = (
        f"https://news.google.com/rss/search?"
        f"q={query}&hl={language}"
        f"&gl={country}"
        f"&ceid={country}:{language}"
    )

    feed = feedparser.parse(url)

    rows = []

    for item in feed.entries:

        source = ""

        try:
            source = item.source.title
        except:
            pass

        try:
            dt = datetime(*item.published_parsed[:6])
        except:
            dt = None

        rows.append(
            {
                "Title": item.title,
                "Source": source,
                "Published": item.get("published", ""),
                "Published_DT": dt,
                "Link": item.link,
            }
        )

    return pd.DataFrame(rows)


def filter_period(df, period):

    if period == "All":
        return df

    now = datetime.utcnow()

    mapping = {
        "24 Hours": 24,
        "7 Days": 168,
        "30 Days": 720,
    }

    limit = mapping.get(period)

    if not limit:
        return df

    df = df.copy()

    df["Age"] = (
        pd.to_datetime(df["Published_DT"])
        .apply(
            lambda x:
            (now - x).total_seconds() / 3600
            if pd.notnull(x)
            else 999999
        )
    )

    return df[df["Age"] <= limit]


# =====================================================
# HEADER
# =====================================================

st.markdown(
    """
    <div class="title">
        📰 Technology News Dashboard
    </div>
    <div class="subtitle">
        Real-time Technology News Monitoring using Google News RSS
    </div>
    """,
    unsafe_allow_html=True,
)

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.header("🔍 Search Filter")

keyword = st.sidebar.text_input(
    "Keyword",
    value="Artificial Intelligence"
)

language = st.sidebar.selectbox(
    "Language",
    [
        "English",
        "Indonesian",
        "Japanese",
        "German",
        "French",
    ]
)

period = st.sidebar.selectbox(
    "Time Range",
    [
        "All",
        "24 Hours",
        "7 Days",
        "30 Days",
    ]
)

search_btn = st.sidebar.button(
    "🚀 Search News",
    use_container_width=True,
)

# =====================================================
# LANGUAGE MAP
# =====================================================

language_map = {
    "English": ("en", "US"),
    "Indonesian": ("id", "ID"),
    "Japanese": ("ja", "JP"),
    "German": ("de", "DE"),
    "French": ("fr", "FR"),
}

# =====================================================
# MAIN
# =====================================================

if search_btn:

    lang_code, country_code = language_map[language]

    with st.spinner("Collecting latest news..."):

        df = get_google_news(
            keyword=keyword,
            language=lang_code,
            country=country_code,
        )

        df = filter_period(df, period)

    if len(df) == 0:

        st.warning("No news found.")

    else:

        df = df.sort_values(
            by="Published_DT",
            ascending=False
        )

        total_articles = len(df)
        total_sources = df["Source"].nunique()

        # =================================================
        # KPI SUMMARY
        # =================================================

        st.subheader("📊 Dashboard Summary")

        m1, m2, m3, m4 = st.columns(4)

        with m1:
            st.metric(
                "Articles",
                f"{total_articles:,}"
            )

        with m2:
            st.metric(
                "Sources",
                f"{total_sources:,}"
            )

        with m3:
            st.metric(
                "Language",
                language
            )

        with m4:
            st.metric(
                "Period",
                period
            )

        st.divider()

        # =================================================
        # DOWNLOAD
        # =================================================

        csv = df.to_csv(index=False)

        st.download_button(
            label="⬇ Download CSV",
            data=csv,
            file_name="technology_news.csv",
            mime="text/csv",
        )

        st.divider()

        # =================================================
        # TABLE
        # =================================================

        st.subheader("🗂 News Table")

        st.dataframe(
            df[
                [
                    "Title",
                    "Source",
                    "Published",
                    "Link",
                ]
            ],
            use_container_width=True,
            height=450,
        )

        st.divider()

        # =================================================
        # ARTICLE CARDS
        # =================================================

        st.subheader("📰 Latest Articles")

        for _, row in df.head(20).iterrows():

            st.markdown(
                f"""
                <div class="news-card">

                <h4>
                    <a href="{row['Link']}" target="_blank">
                    {row['Title']}
                    </a>
                </h4>

                <div class="source">
                    🏢 {row['Source']}
                </div>

                <div class="published">
                    🕒 {row['Published']}
                </div>

                </div>
                """,
                unsafe_allow_html=True,
            )

else:

    st.info(
        """
        ### Welcome

        Enter a keyword from the left panel and click **Search News**.

        Suggested Keywords:

        - Artificial Intelligence
        - OpenAI
        - Microsoft Copilot
        - Nvidia
        - Data Center
        - Cloud Computing
        - Cybersecurity
        - Quantum Computing
        - Google Gemini
        - Autonomous Vehicle
        """
    )