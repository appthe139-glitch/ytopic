import sys
import argparse
from pytrends.request import TrendReq
import random

def get_trending_topics(keyword):
    print(f"--- Searching for trends related to: {keyword} ---")
    try:
        pytrends = TrendReq(hl='en-US', tz=360)
        pytrends.build_payload([keyword], cat=0, timeframe='today 12-m', geo='', gprop='')
        
        # Related Queries
        related_queries = pytrends.related_queries()
        
        if not related_queries[keyword]['top'] is None:
            print("\n[Top Related Queries]")
            top_queries = related_queries[keyword]['top'].head(5)
            for index, row in top_queries.iterrows():
                print(f"- {row['query']} (Score: {row['value']})")
        
        if not related_queries[keyword]['rising'] is None:
            print("\n[Rising Trends (Great for thumbnails!)]")
            rising_queries = related_queries[keyword]['rising'].head(5)
            for index, row in rising_queries.iterrows():
                print(f"- {row['query']} (+{row['value']}%)")
                
        # Simple Suggestion Engine
        templates = [
            "How to use {query} for WordPress Automation",
            "5 Secrets of {query} you didn't know",
            "Why {query} is the future of AI in 2025",
            "Step-by-Step: Master {query} in 10 minutes",
            "I built a website using ONLY {query} (Results inside)"
        ]
        
        print("\n[Suggested Video Titles]")
        all_queries = []
        if not related_queries[keyword]['top'] is None:
            all_queries.extend(related_queries[keyword]['top']['query'].tolist())
        if not related_queries[keyword]['rising'] is None:
            all_queries.extend(related_queries[keyword]['rising']['query'].tolist())
            
        if all_queries:
            for _ in range(5):
                q = random.choice(all_queries)
                t = random.choice(templates).format(query=q.title())
                print(f"- {t}")
        else:
            print("- No specific queries found. Try a broader keyword like 'AI' or 'WordPress'.")

    except Exception as e:
        print(f"Error fetching data: {e}")
        print("\nNote: Sometimes Google Trends blocks excessive requests. Try again in a few minutes.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="YouTube AI Topic Finder")
    parser.add_argument("keyword", type=str, help="The main topic/keyword to search for")
    args = parser.parse_args()
    
    get_trending_topics(args.keyword)
