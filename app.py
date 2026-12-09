<<<<<<< HEAD
import streamlit as st
import pandas as pd
import feedparser
import urllib.parse
from datetime import datetime
import pytz

# ==========================================
# PAGE CONFIG
# ==========================================
st.set_page_config(
    page_title="Technology News Scraper",
    page_icon="📰",
    layout="wide",
)

# ==========================================
# FUNCTIONS
# ==========================================

def get_google_news(keyword, language="en", country="US", max_results=50):
    """
    Get news from Google News RSS
    """

    query = urllib.parse.quote(keyword)

    rss_url = (
        f"https://news.google.com/rss/search?"
        f"q={query}&hl={language}&gl={country}&ceid={country}:{language}"
    )

    feed = feedparser.parse(rss_url)

    news_list = []

    for entry in feed.entries[:max_results]:

        published = entry.get("published", "")

        try:
            published_dt = datetime(*entry.published_parsed[:6])
        except:
            published_dt = None

        source = ""

        if "source" in entry:
            try:
                source = entry.source.title
            except:
                source = ""

        news_list.append(
            {
                "Title": entry.title,
                "Source": source,
                "Published": published,
                "Published_DT": published_dt,
                "Link": entry.link,
            }
        )

    return pd.DataFrame(news_list)


def filter_by_period(df, period):
    """
    Filter data by age
    """

    if df.empty:
        return df

    now = datetime.utcnow()

    if period == "24 Hours":
        hours = 24
    elif period == "7 Days":
        hours = 24 * 7
    elif period == "30 Days":
        hours = 24 * 30
    else:
        return df

    df = df.copy()

    df["Age_Hours"] = (
        pd.to_datetime(df["Published_DT"], errors="coerce")
        .apply(
            lambda x: (
                (now - x.replace(tzinfo=None)).total_seconds() / 3600
                if pd.notnull(x)
                else 999999
            )
        )
    )

    return df[df["Age_Hours"] <= hours]


# ==========================================
# HEADER
# ==========================================

st.title("📰 Technology News Scraper")
st.caption("Google News RSS | Streamlit | Python")

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.header("Search Filter")

keyword = st.sidebar.text_input(
    "Keyword",
    value="Artificial Intelligence"
)

language_option = st.sidebar.selectbox(
    "Language",
    [
        "English",
        "Indonesian",
        "Japanese",
        "French",
        "German",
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

max_results = st.sidebar.slider(
    "Maximum Articles",
    min_value=10,
    max_value=100,
    value=50,
    step=10,
)

search_button = st.sidebar.button(
    "🔍 Search News",
    use_container_width=True,
)

# ==========================================
# LANGUAGE MAPPING
# ==========================================

language_map = {
    "English": ("en", "US"),
    "Indonesian": ("id", "ID"),
    "Japanese": ("ja", "JP"),
    "French": ("fr", "FR"),
    "German": ("de", "DE"),
}

# ==========================================
# SEARCH
# ==========================================

if search_button:

    lang_code, country_code = language_map[language_option]

    with st.spinner("Fetching latest news..."):

        df = get_google_news(
            keyword=keyword,
            language=lang_code,
            country=country_code,
            max_results=max_results,
        )

        df = filter_by_period(df, period)

    if df.empty:

        st.warning("No news found.")

    else:

        df = df.sort_values(
            by="Published_DT",
            ascending=False
        )

        # ==========================
        # METRICS
        # ==========================

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Articles Found",
                len(df)
            )

        with col2:
            st.metric(
                "Language",
                language_option
            )

        with col3:
            st.metric(
                "Period",
                period
            )

        st.divider()

        # ==========================
        # DOWNLOAD CSV
        # ==========================

        csv = df[
            [
                "Title",
                "Source",
                "Published",
                "Link",
            ]
        ].to_csv(index=False)

        st.download_button(
            label="⬇ Download CSV",
            data=csv,
            file_name="technology_news.csv",
            mime="text/csv",
        )

        st.divider()

        # ==========================
        # TABLE
        # ==========================

        show_df = df[
            [
                "Title",
                "Source",
                "Published",
                "Link",
            ]
        ]

        st.dataframe(
            show_df,
            use_container_width=True,
            height=500
        )

        st.divider()

        # ==========================
        # NEWS CARDS
        # ==========================

        st.subheader("Latest Articles")

        for _, row in show_df.iterrows():

            with st.container():

                st.markdown(
                    f"### [{row['Title']}]({row['Link']})"
                )

                c1, c2 = st.columns(2)

                with c1:
                    st.write(
                        f"**Source:** {row['Source']}"
                    )

                with c2:
                    st.write(
                        f"**Published:** {row['Published']}"
                    )

                st.markdown("---")

else:

    st.info(
        """
        Enter a keyword in the sidebar and click **Search News**.
        
        Example keywords:
        - Artificial Intelligence
        - Microsoft Copilot
        - OpenAI
        - Cyber Security
        - Data Center
        - Cloud Computing
        """
=======
import streamlit as st
import pandas as pd
import feedparser
import urllib.parse
from datetime import datetime
import pytz

# ==========================================
# PAGE CONFIG
# ==========================================
st.set_page_config(
    page_title="Technology News Scraper",
    page_icon="📰",
    layout="wide",
)

# ==========================================
# FUNCTIONS
# ==========================================

def get_google_news(keyword, language="en", country="US", max_results=50):
    """
    Get news from Google News RSS
    """

    query = urllib.parse.quote(keyword)

    rss_url = (
        f"https://news.google.com/rss/search?"
        f"q={query}&hl={language}&gl={country}&ceid={country}:{language}"
    )

    feed = feedparser.parse(rss_url)

    news_list = []

    for entry in feed.entries[:max_results]:

        published = entry.get("published", "")

        try:
            published_dt = datetime(*entry.published_parsed[:6])
        except:
            published_dt = None

        source = ""

        if "source" in entry:
            try:
                source = entry.source.title
            except:
                source = ""

        news_list.append(
            {
                "Title": entry.title,
                "Source": source,
                "Published": published,
                "Published_DT": published_dt,
                "Link": entry.link,
            }
        )

    return pd.DataFrame(news_list)


def filter_by_period(df, period):
    """
    Filter data by age
    """

    if df.empty:
        return df

    now = datetime.utcnow()

    if period == "24 Hours":
        hours = 24
    elif period == "7 Days":
        hours = 24 * 7
    elif period == "30 Days":
        hours = 24 * 30
    else:
        return df

    df = df.copy()

    df["Age_Hours"] = (
        pd.to_datetime(df["Published_DT"], errors="coerce")
        .apply(
            lambda x: (
                (now - x.replace(tzinfo=None)).total_seconds() / 3600
                if pd.notnull(x)
                else 999999
            )
        )
    )

    return df[df["Age_Hours"] <= hours]


# ==========================================
# HEADER
# ==========================================

st.title("📰 Technology News Scraper")
st.caption("Google News RSS | Streamlit | Python")

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.header("Search Filter")

keyword = st.sidebar.text_input(
    "Keyword",
    value="Artificial Intelligence"
)

language_option = st.sidebar.selectbox(
    "Language",
    [
        "English",
        "Indonesian",
        "Japanese",
        "French",
        "German",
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

max_results = st.sidebar.slider(
    "Maximum Articles",
    min_value=10,
    max_value=100,
    value=50,
    step=10,
)

search_button = st.sidebar.button(
    "🔍 Search News",
    use_container_width=True,
)

# ==========================================
# LANGUAGE MAPPING
# ==========================================

language_map = {
    "English": ("en", "US"),
    "Indonesian": ("id", "ID"),
    "Japanese": ("ja", "JP"),
    "French": ("fr", "FR"),
    "German": ("de", "DE"),
}

# ==========================================
# SEARCH
# ==========================================

if search_button:

    lang_code, country_code = language_map[language_option]

    with st.spinner("Fetching latest news..."):

        df = get_google_news(
            keyword=keyword,
            language=lang_code,
            country=country_code,
            max_results=max_results,
        )

        df = filter_by_period(df, period)

    if df.empty:

        st.warning("No news found.")

    else:

        df = df.sort_values(
            by="Published_DT",
            ascending=False
        )

        # ==========================
        # METRICS
        # ==========================

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Articles Found",
                len(df)
            )

        with col2:
            st.metric(
                "Language",
                language_option
            )

        with col3:
            st.metric(
                "Period",
                period
            )

        st.divider()

        # ==========================
        # DOWNLOAD CSV
        # ==========================

        csv = df[
            [
                "Title",
                "Source",
                "Published",
                "Link",
            ]
        ].to_csv(index=False)

        st.download_button(
            label="⬇ Download CSV",
            data=csv,
            file_name="technology_news.csv",
            mime="text/csv",
        )

        st.divider()

        # ==========================
        # TABLE
        # ==========================

        show_df = df[
            [
                "Title",
                "Source",
                "Published",
                "Link",
            ]
        ]

        st.dataframe(
            show_df,
            use_container_width=True,
            height=500
        )

        st.divider()

        # ==========================
        # NEWS CARDS
        # ==========================

        st.subheader("Latest Articles")

        for _, row in show_df.iterrows():

            with st.container():

                st.markdown(
                    f"### [{row['Title']}]({row['Link']})"
                )

                c1, c2 = st.columns(2)

                with c1:
                    st.write(
                        f"**Source:** {row['Source']}"
                    )

                with c2:
                    st.write(
                        f"**Published:** {row['Published']}"
                    )

                st.markdown("---")

else:

    st.info(
        """
        Enter a keyword in the sidebar and click **Search News**.
        
        Example keywords:
        - Artificial Intelligence
        - Microsoft Copilot
        - OpenAI
        - Cyber Security
        - Data Center
        - Cloud Computing
        """
>>>>>>> f669148139eb3c8463e1a7293e37d853909be370
    )