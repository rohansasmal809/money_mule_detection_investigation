#!/usr/bin/env python3
"""
Command Line Interface for money_mule_detection_investigation

Usage:
    python cli.py --query "your query here"
    python cli.py --interactive
"""

import argparse
import sys
import logging
from src.network import MoneyMuleDetectionInvestigationNetwork
from src.config import get_config

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(description="money_mule_detection_investigation Agent Network")
    parser.add_argument("--query", "-q", type=str, help="Query to process")
    parser.add_argument("--interactive", "-i", action="store_true", help="Interactive mode")
    parser.add_argument("--provider", type=str, default="openai", help="LLM provider (openai, anthropic, google)")
    parser.add_argument("--model", type=str, help="Model name (overrides config)")
    
    args = parser.parse_args()
    
    # Load config
    config = get_config()
    
    # Initialize network
    logger.info("Initializing money_mule_detection_investigation network...")
    network = MoneyMuleDetectionInvestigationNetwork(
        llm_provider=args.provider,
        model_name=args.model or config.model_name
    )
    logger.info("Network initialized successfully!")
    
    if args.interactive:
        run_interactive(network)
    elif args.query:
        run_single_query(network, args.query)
    else:
        show_help(network)


def run_single_query(network, query: str):
    """Run a single query"""
    print(f"\nQuery: {query}")
    print("=" * 80)
    
    try:
        response = network.query(query)
        print(f"\nResponse:\n{response}")
    except Exception as e:
        logger.error(f"Error processing query: {e}")
        sys.exit(1)


def run_interactive(network):
    """Run in interactive mode"""
    print("\nmoney_mule_detection_investigation - Interactive Mode")
    print("=" * 80)
    print("Type 'exit' or 'quit' to end the session\n")
    
    chat_history = []
    
    while True:
        try:
            query = input("You: ").strip()
            
            if query.lower() in ['exit', 'quit', 'q']:
                print("Goodbye!")
                break
            
            if not query:
                continue
            
            response = network.query(query, chat_history)
            print(f"\nAgent: {response}\n")
            
            # Update chat history
            chat_history.append({"role": "user", "content": query})
            chat_history.append({"role": "assistant", "content": response})
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            logger.error(f"Error: {e}")


def show_help(network):
    """Show help and sample queries"""
    print("\nmoney_mule_detection_investigation Agent Network")
    print("=" * 80)
    print("\nUsage:")
    print("  python cli.py --query \"your query here\"")
    print("  python cli.py --interactive")
    
    sample_queries = network.get_sample_queries()
    if sample_queries:
        print("\nSample Queries:")
        for i, query in enumerate(sample_queries, 1):
            print(f"  {i}. {query}")
    
    print("\nFor more information, see README.md")


if __name__ == "__main__":
    main()