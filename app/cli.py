# Usage:
#   python app/cli.py "Summarize ./data/sample.md in 3 bullets."
from agent import create_agent
import sys

def main():
    prompt = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else (
        "Summarize ./data/sample.md in three bullet points."
    )
    agent = create_agent()
    print(agent(prompt))

if __name__ == "__main__":
    main()
