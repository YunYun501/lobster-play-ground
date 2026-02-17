#!/usr/bin/env python3
"""
Find and list influential reinforcement learning papers from arXiv
"""

import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
import json

class RLPaperFinder:
    def __init__(self):
        self.base_url = "http://export.arxiv.org/api/query"
        
    def search_papers(self, query, max_results=5, sort_by="submittedDate", sort_order="descending"):
        """Search for papers on arXiv"""
        encoded_query = urllib.parse.quote(query)
        url = f"{self.base_url}?search_query=all:{encoded_query}&start=0&max_results={max_results}&sortBy={sort_by}&sortOrder={sort_order}"
        
        try:
            with urllib.request.urlopen(url, timeout=10) as response:
                data = response.read().decode('utf-8')
            return data
        except Exception as e:
            print(f"[ERROR] Failed to fetch papers: {e}")
            return None
    
    def parse_papers(self, xml_data):
        """Parse arXiv XML response"""
        if not xml_data:
            return []
        
        papers = []
        root = ET.fromstring(xml_data)
        ns = {'atom': 'http://www.w3.org/2005/Atom', 'arxiv': 'http://arxiv.org/schemas/atom'}
        
        entries = root.findall('atom:entry', ns)
        
        for entry in entries:
            paper = {}
            
            # Title
            title_elem = entry.find('atom:title', ns)
            paper['title'] = title_elem.text.strip() if title_elem is not None else "No title"
            
            # Authors
            authors = entry.findall('atom:author', ns)
            paper['authors'] = []
            for author in authors:
                name_elem = author.find('atom:name', ns)
                if name_elem is not None:
                    paper['authors'].append(name_elem.text)
            
            # Abstract
            summary_elem = entry.find('atom:summary', ns)
            paper['abstract'] = summary_elem.text.strip() if summary_elem is not None else "No abstract"
            
            # Date
            published_elem = entry.find('atom:published', ns)
            paper['published'] = published_elem.text[:10] if published_elem is not None else "Unknown"
            
            # PDF link
            paper['pdf_url'] = None
            for link in entry.findall('atom:link', ns):
                if link.get('title') == 'pdf':
                    paper['pdf_url'] = link.get('href')
                    break
            
            # arXiv ID
            id_elem = entry.find('atom:id', ns)
            if id_elem is not None:
                paper['arxiv_id'] = id_elem.text.split('/')[-1]
            else:
                paper['arxiv_id'] = "Unknown"
            
            papers.append(paper)
        
        return papers
    
    def display_papers(self, papers, category):
        """Display papers in a readable format"""
        if not papers:
            print(f"[INFO] No papers found for '{category}'")
            return
        
        print(f"\n{'='*100}")
        print(f"CATEGORY: {category.upper()}")
        print(f"{'='*100}\n")
        
        for i, paper in enumerate(papers, 1):
            print(f"PAPER {i}: {paper['title']}")
            print(f"arXiv ID: {paper['arxiv_id']}")
            print(f"Authors: {', '.join(paper['authors'][:3])}" + 
                  ("..." if len(paper['authors']) > 3 else ""))
            print(f"Published: {paper.get('published', paper.get('year', 'Unknown'))}")
            
            # Truncate abstract for display
            abstract = paper['abstract']
            if len(abstract) > 300:
                abstract = abstract[:300] + "..."
            print(f"Abstract: {abstract}")
            
            if paper['pdf_url']:
                print(f"PDF: {paper['pdf_url']}")
            
            print(f"{'-'*100}\n")
    
    def get_classic_rl_papers(self):
        """Get information about classic RL papers (these might not be on arXiv)"""
        classic_papers = [
            {
                'title': 'Playing Atari with Deep Reinforcement Learning',
                'authors': ['Volodymyr Mnih', 'Koray Kavukcuoglu', 'David Silver', 'Alex Graves', 'Ioannis Antonoglou', 'Daan Wierstra', 'Martin Riedmiller'],
                'year': '2013',
                'abstract': 'The first paper to demonstrate that a deep neural network can learn successful control policies from raw video data in complex environments like Atari games.',
                'pdf_url': 'https://arxiv.org/pdf/1312.5602.pdf',
                'arxiv_id': '1312.5602'
            },
            {
                'title': 'Human-level control through deep reinforcement learning',
                'authors': ['Volodymyr Mnih', 'Koray Kavukcuoglu', 'David Silver', 'Andrei A. Rusu', 'Joel Veness', 'Marc G. Bellemare', 'Alex Graves', 'Martin Riedmiller', 'Andreas K. Fidjeland', 'Georg Ostrovski', 'Stig Petersen', 'Charles Beattie', 'Amir Sadik', 'Ioannis Antonoglou', 'Helen King', 'Dharshan Kumaran', 'Daan Wierstra', 'Shane Legg', 'Demis Hassabis'],
                'year': '2015',
                'abstract': 'Published in Nature, this paper showed that the DQN algorithm could achieve human-level performance across many Atari 2600 games.',
                'pdf_url': 'https://www.nature.com/articles/nature14236.pdf',
                'arxiv_id': 'N/A (Nature)'
            },
            {
                'title': 'Trust Region Policy Optimization',
                'authors': ['John Schulman', 'Sergey Levine', 'Philipp Moritz', 'Michael I. Jordan', 'Pieter Abbeel'],
                'year': '2015',
                'abstract': 'Introduces TRPO, a policy optimization method that monotonically improves performance by taking the largest step possible while satisfying a KL divergence constraint.',
                'pdf_url': 'https://arxiv.org/pdf/1502.05477.pdf',
                'arxiv_id': '1502.05477'
            },
            {
                'title': 'Proximal Policy Optimization Algorithms',
                'authors': ['John Schulman', 'Filip Wolski', 'Prafulla Dhariwal', 'Alec Radford', 'Oleg Klimov'],
                'year': '2017',
                'abstract': 'PPO is a family of policy optimization methods that use a clipped objective to prevent excessively large policy updates, making it more stable than TRPO.',
                'pdf_url': 'https://arxiv.org/pdf/1707.06347.pdf',
                'arxiv_id': '1707.06347'
            },
            {
                'title': 'Soft Actor-Critic: Off-Policy Maximum Entropy Deep Reinforcement Learning with a Stochastic Actor',
                'authors': ['Tuomas Haarnoja', 'Aurick Zhou', 'Pieter Abbeel', 'Sergey Levine'],
                'year': '2018',
                'abstract': 'SAC is an off-policy actor-critic deep RL algorithm based on the maximum entropy reinforcement learning framework.',
                'pdf_url': 'https://arxiv.org/pdf/1801.01290.pdf',
                'arxiv_id': '1801.01290'
            }
        ]
        return classic_papers

def main():
    """Main function"""
    print("\n" + "="*100)
    print("REINFORCEMENT LEARNING PAPERS FINDER")
    print("="*100)
    
    finder = RLPaperFinder()
    
    # 1. Show classic RL papers
    print("\n[INFO] Loading classic reinforcement learning papers...")
    classic_papers = finder.get_classic_rl_papers()
    finder.display_papers(classic_papers, "Classic RL Papers")
    
    # 2. Search for recent RL papers on arXiv
    print("\n[INFO] Searching for recent RL papers on arXiv...")
    
    search_queries = [
        "reinforcement learning",
        "deep reinforcement learning",
        "offline reinforcement learning",
        "multi-agent reinforcement learning"
    ]
    
    for query in search_queries:
        print(f"\n[INFO] Searching for: '{query}'...")
        xml_data = finder.search_papers(query, max_results=3)
        if xml_data:
            papers = finder.parse_papers(xml_data)
            finder.display_papers(papers, query)
    
    # 3. Provide instructions for downloading
    print("\n" + "="*100)
    print("HOW TO DOWNLOAD PAPERS:")
    print("="*100)
    print("\n1. Copy the PDF URL from any paper above")
    print("2. Open the URL in your web browser")
    print("3. Use 'Save As' to download the PDF")
    print("\nOr use wget/curl from command line:")
    print("  wget https://arxiv.org/pdf/1707.06347.pdf")
    print("  curl -O https://arxiv.org/pdf/1707.06347.pdf")
    print("\n[INFO] Note: Most arXiv papers are freely available for download.")
    print("[INFO] For Nature papers, check your institutional access or use arXiv versions.")
    print("="*100)

if __name__ == "__main__":
    main()