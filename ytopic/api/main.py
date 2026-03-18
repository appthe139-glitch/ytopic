from fastapi import FastAPI
from pytrends.request import TrendReq
import random

app = FastAPI()

@app.get("/api/trending")
def get_trending(keyword: str):
    try:
        pytrends = TrendReq(hl='en-US', tz=360)
        pytrends.build_payload([keyword], cat=0, timeframe='today 12-m', geo='', gprop='')
        
        related_queries = pytrends.related_queries()
        
        top = []
        rising = []
        
        if not related_queries[keyword]['top'] is None:
            top = related_queries[keyword]['top'].head(10).to_dict('records')
            
        if not related_queries[keyword]['rising'] is None:
            rising = related_queries[keyword]['rising'].head(10).to_dict('records')
            
        templates = [
            "How to use {query} for WordPress Automation",
            "5 Secrets of {query} you didn't know",
            "Why {query} is the future of AI in 2025",
            "Step-by-Step: Master {query} in 10 minutes",
            "I built a website using ONLY {query} (Results inside)",
            "{query} is a Game Changer!",
            "Stop using {query} without watching this"
        ]
        
        all_q = [q['query'] for q in top] + [q['query'] for q in rising]
        titles = []
        if all_q:
            for _ in range(5):
                q = random.choice(all_q)
                titles.append(random.choice(templates).format(query=q.title()))
        
        return {
            "top": top,
            "rising": rising,
            "titles": titles
        }
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
