"""CLI for Source Credibility Scorer. Mock/offline by default."""
import argparse
from source_credibility_scorer import run_demo

def main():
    ap=argparse.ArgumentParser(description="Source Credibility Scorer")
    ap.add_argument("--demo",action="store_true",help="run the offline mock demo (default)")
    ap.parse_args()
    print(run_demo())

if __name__=="__main__":
    main()
