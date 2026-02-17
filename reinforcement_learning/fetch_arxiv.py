#!/usr/bin/env python3
"""
Fetch recent reinforcement learning papers from arXiv
"""

import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime

def fetch_arxiv_papers(query="reinforcement learning", max_results=10):
    """Fetch papers from arXiv API"""
    
    # URL encode the query
    import urllib.parse
    encoded_query = urllib.parse.quote(query)
    
    # arXiv API endpoint
    url = f'http://export.arxiv.org/api/query?search_query=all:{encoded_query}&start=0&max_results={max_results}&sortBy=submittedDate&sortOrder=descending'
    
    print(f"[INFO] Searching arXiv for: '{query}'")
    print("=" * 80)
    
    try:
        # Fetch data from arXiv
        with urllib.request.urlopen(url) as response:
            data = response.read().decode('utf-8')
        
        # Parse the XML response
        root = ET.fromstring(data)
        
        # Namespace for arXiv
        ns = {'atom': 'http://www.w3.org/2005/Atom', 'arxiv': 'http://arxiv.org/schemas/atom'}
        
        entries = root.findall('atom:entry', ns)
        
        if not entries:
            print("[WARNING] No papers found!")
            return
        
        print(f"[INFO] Found {len(entries)} papers")
        print()
        
        for i, entry in enumerate(entries, 1):
            # Extract paper information
            title = entry.find('atom:title', ns)
            title_text = title.text.strip() if title is not None else "No title"
            
            # Get authors
            authors = entry.findall('atom:author', ns)
            author_names = []
            for author in authors:
                name_elem = author.find('atom:name', ns)
                if name_elem is not None:
                    author_names.append(name_elem.text)
            
            # Get abstract
            summary = entry.find('atom:summary', ns)
            summary_text = summary.text.strip() if summary is not None else "No abstract available"
            
            # Get publication date
            published = entry.find('atom:published', ns)
            published_date = published.text[:10] if published is not None else "Unknown date"
            
            # Find PDF link
            pdf_link = None
            for link in entry.findall('atom:link', ns):
                if link.get('title') == 'pdf':
                    pdf_link = link.get('href')
                    break
            
            # Display paper info
            print(f"Paper {i}: {title_text}")
            print(f"Authors: {', '.join(author_names[:3])}" + ("..." if len(author_names) > 3 else ""))
            print(f"Published: {published_date}")
            print(f"Abstract: {summary_text[:250]}..." if len(summary_text) > 250 else f"Abstract: {summary_text}")
            if pdf_link:
                print(f"PDF URL: {pdf_link}")
            print("-" * 80)
            print()
            
    except Exception as e:
        print(f"[ERROR] Could not fetch from arXiv: {e}")
        print("[INFO] Please check your internet connection or try again later.")

def main():
    """Main function"""
    print("Reinforcement Learning Papers from arXiv")
    print("=" * 80)
    
    # Search for different RL topics
    queries = [
        "reinforcement learning",
        "deep reinforcement learning",
        "multi-agent reinforcement learning",
        "offline reinforcement learning",
        "meta reinforcement learning"
    ]
    
    for query in queries[:2]:  # Just show first 2 queries for brevity
        fetch_arxiv_papers(query, max_results=3)
        print("\n" + "=" * 80 + "\n")

if __name__ == "__main__":
    main()