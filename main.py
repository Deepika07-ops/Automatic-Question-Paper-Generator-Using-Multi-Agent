import asyncio, argparse, os

def main():
    parser = argparse.ArgumentParser(description='CogniSort')
    parser.add_argument('--input',  required=True,      help='Input file (pdf/docx/txt)')
    parser.add_argument('--output', default='results/', help='Output folder')
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"ERROR: File not found → {args.input}")
        return

    import os
    api_key = os.getenv("ANTHROPIC_API_KEY")

    from orchestrator import Orchestrator
    asyncio.run(Orchestrator(api_key).process(args.input, args.output))

if __name__ == '__main__':
    main()
