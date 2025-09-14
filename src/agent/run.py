import argparse
import logging
from .agent import ResearchAgent

# Basic logging setup
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler()]
)

def main():
    parser = argparse.ArgumentParser(description="Run the Research Agent")
    parser.add_argument("query", type=str, help="Research query to process")
    args = parser.parse_args()

    agent = ResearchAgent()
    result = agent.run(args.query)

    print("\n=== Research Result ===")
    print(result)

if __name__ == "__main__":
    main()
