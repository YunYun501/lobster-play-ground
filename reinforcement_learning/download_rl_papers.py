#!/usr/bin/env python3
"""
Script to download reinforcement learning papers
"""

import os
import urllib.request

def download_paper(url, filename):
    """Download a paper from URL to filename"""
    try:
        print(f"[INFO] Downloading: {filename}")
        urllib.request.urlretrieve(url, filename)
        print(f"[SUCCESS] Downloaded: {filename}")
        return True
    except Exception as e:
        print(f"[ERROR] Failed to download {filename}: {e}")
        return False

def main():
    """Main function to download RL papers"""
    
    # Create directory for papers
    papers_dir = "rl_papers"
    if not os.path.exists(papers_dir):
        os.makedirs(papers_dir)
        print(f"[INFO] Created directory: {papers_dir}")
    
    # List of classic RL papers to download
    papers_to_download = [
        {
            "name": "Playing_Atari_with_Deep_Reinforcement_Learning.pdf",
            "url": "https://arxiv.org/pdf/1312.5602.pdf"
        },
        {
            "name": "Trust_Region_Policy_Optimization.pdf",
            "url": "https://arxiv.org/pdf/1502.05477.pdf"
        },
        {
            "name": "Proximal_Policy_Optimization_Algorithms.pdf",
            "url": "https://arxiv.org/pdf/1707.06347.pdf"
        },
        {
            "name": "Soft_Actor_Critic.pdf",
            "url": "https://arxiv.org/pdf/1801.01290.pdf"
        },
        {
            "name": "Deep_Reinforcement_Learning_Double_Q_learning.pdf",
            "url": "https://arxiv.org/pdf/1509.06461.pdf"
        }
    ]
    
    print("="*80)
    print("REINFORCEMENT LEARNING PAPERS DOWNLOADER")
    print("="*80)
    print(f"[INFO] Papers will be saved to: {papers_dir}/")
    print()
    
    # Download papers
    success_count = 0
    for paper in papers_to_download:
        filename = os.path.join(papers_dir, paper["name"])
        if download_paper(paper["url"], filename):
            success_count += 1
    
    print()
    print("="*80)
    print(f"DOWNLOAD SUMMARY:")
    print(f"- Attempted: {len(papers_to_download)} papers")
    print(f"- Successful: {success_count} papers")
    print(f"- Failed: {len(papers_to_download) - success_count} papers")
    print()
    
    if success_count > 0:
        print("[INFO] To view downloaded papers:")
        print(f"  cd {papers_dir}")
        print("  dir (or ls on Unix)")
    else:
        print("[WARNING] No papers were downloaded.")
        print("[INFO] You can manually download papers using the URLs above.")
    
    print("="*80)

if __name__ == "__main__":
    main()