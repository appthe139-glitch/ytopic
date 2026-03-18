import streamlit as st
from pytrends.request import TrendReq
import random
import pandas as pd

st.set_page_config(page_title="YouTube AI Topic Finder", page_icon="🚀")

st.title("🚀 YouTube AI Topic Finder")
st.markdown("Enter a keyword to find trending topics and video titles for your channel.")

keyword = st.text_input("Enter Keyword (e.g., WordPress AI, Automation)", "WordPress AI")

if st.button("Find Trending Topics"):
    with st.spinner(f"Searching for trends related to '{keyword}'..."):
        try:
            pytrends = TrendReq(hl='en-US', tz=360)
            pytrends.build_payload([keyword], cat=0, timeframe='today 12-m', geo='', gprop='')
            
            related_queries = pytrends.related_queries()
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("🔥 Top Queries")
                if not related_queries[keyword]['top'] is None:
                    st.table(related_queries[keyword]['top'].head(10))
                else:
                    st.write("No top queries found.")
            
            with col2:
                st.subheader("📈 Rising Trends")
                if not related_queries[keyword]['rising'] is None:
                    st.table(related_queries[keyword]['rising'].head(10))
                else:
                    st.write("No rising trends found.")
                    
            st.divider()
            st.subheader("🎬 Suggested Video Titles")
            
            templates = [
                "How to use {query} for WordPress Automation",
                "5 Secrets of {query} you didn't know",
                "Why {query} is the future of AI in 2025",
                "Step-by-Step: Master {query} in 10 minutes",
                "I built a website using ONLY {query} (Results inside)",
                "{query} is a Game Changer! (Full Tutorial)",
                "Don't use {query} until you watch this!"
            ]
            
            all_queries = []
            if not related_queries[keyword]['top'] is None:
                all_queries.extend(related_queries[keyword]['top']['query'].tolist())
            if not related_queries[keyword]['rising'] is None:
                all_queries.extend(related_queries[keyword]['rising']['query'].tolist())
                
            if all_queries:
                suggestions = []
                for _ in range(7):
                    q = random.choice(all_queries)
                    t = random.choice(templates).format(query=q.title())
                    suggestions.append(t)
                
                for s in suggestions:
                    st.success(s)
            else:
                st.info("No specific queries found to generate titles. Try a broader keyword.")

        except Exception as e:
            st.error(f"Error: {e}")
            st.info("Note: Google Trends sometimes limits requests. Please try again in a few seconds.")

st.sidebar.markdown("### How to Grow?")
st.sidebar.info("1. Focus on AI Automation\n2. Use 'How-to' titles\n3. High-quality Thumbnails")
