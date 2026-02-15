
import streamlit as st
import feedparser
import datetime
import urllib.parse

# --- Page Configuration ---
st.set_page_config(
    page_title="Cat News 🐱",
    page_icon="🐱",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --- Custom CSS for Card Design ---
st.markdown("""
    <style>
    .card {
        background-color: #ffffff;
        border-radius: 15px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        transition: transform 0.2s;
        border: 1px solid #e0e0e0;
    }
    .card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 15px rgba(0, 0, 0, 0.15);
    }
    .card-title {
        font-size: 1.2rem;
        font-weight: bold;
        color: #333;
        margin-bottom: 10px;
        text-decoration: none;
    }
    .card-meta {
        font-size: 0.8rem;
        color: #888;
        margin-bottom: 10px;
    }
    .card-summary {
        font-size: 0.95rem;
        color: #555;
        line-height: 1.5;
    }
    .stApp {
        background-color: #f0f2f6; 
    }
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    a {
        text-decoration: none;
        color: inherit;
    }
    a:hover {
        color: #ff4b4b;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Functions ---

def get_news(topic="Cat"):
    """Fetches news from Google News RSS."""
    # Encode the topic for URL
    encoded_topic = urllib.parse.quote(topic)
    
    # Google News RSS URL for specific topic
    # Using 'hl=ja&gl=JP&ceid=JP:ja' for Japanese news
    rss_url = f"https://news.google.com/rss/search?q={encoded_topic}+when:7d&hl=ja&gl=JP&ceid=JP:ja"
    
    feed = feedparser.parse(rss_url)
    return feed.entries

# --- Main App ---

def main():
    st.title("🐱 Latest Cat News")
    st.caption("Curated cat news for you!")

    # Search/Filter (Optional but nice)
    # topic = st.sidebar.text_input("Search Topic", "猫")
    
    with st.spinner('Fetching latest cat news...'):
        try:
            news_items = get_news("猫") # Defaulting to "猫" (Cat in Japanese) as the prompt was in Japanese.
            
            if not news_items:
                st.warning("No news found at the moment. Meow?")
            
            for item in news_items:
                # Cleaning up date
                published_parsed = item.get("published_parsed")
                if published_parsed:
                    date_str = datetime.datetime(*published_parsed[:6]).strftime("%Y-%m-%d %H:%M")
                else:
                    date_str = "Unknown Date"

                # Cleaning up summary (Google News specific)
                # Google News makes summary complex with HTML, let's keep it simple or just title.
                # Actually, Google News 'summary' often contains HTML links. 
                # For clean cards, we might just want to show Title + Date + Source.
                # Let's try to extract source from title if possible, or just use title.
                
                title = item.get("title", "No Title")
                link = item.get("link", "#")
                source = item.get("source", {}).get("title", "Google News")

                # Parse summary to remove HTML if needed, or just display raw if safe? 
                # Streamlit's markdown parses HTML tags mostly.
                # Let's keep it simple: Title as link, Date, Source.
                
                st.markdown(f"""
                <div class="card">
                    <a href="{link}" target="_blank">
                        <div class="card-title">{title}</div>
                    </a>
                    <div class="card-meta">📅 {date_str} | 📰 {source}</div>
                </div>
                """, unsafe_allow_html=True)
                
        except Exception as e:
            st.error(f"Failed to fetch news: {e}")
            
    st.markdown("---")
    st.markdown("Made with ❤️ for Cat Lovers")

if __name__ == "__main__":
    main()
