import argparse
import os
import sys

try:
    import openai
except ImportError:
    openai = None

def compile_prd(raw_text: str) -> str:
    if not openai:
        return "# Mock PRD\n\n**Note**: OpenAI is not installed.\n\n## Summary\n" + raw_text
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "# Mock PRD\n\n**Note**: OPENAI_API_KEY not set.\n\n## Summary\n" + raw_text

    openai.api_key = api_key
    
    sys_prompt = """You are an expert Technical Product Manager.
Take the following unstructured notes and convert them into a professional Product Requirements Document (PRD) in Markdown.
Ensure you include:
- # Project Title
- ## Executive Summary
- ## Functional Requirements (bullet points)
- ## Technical Specifications & Constraints
- ## Out of Scope (if applicable based on notes)

Return ONLY the Markdown content. Do not include introductory text.
"""
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": sys_prompt},
                {"role": "user", "content": f"Raw Notes:\n{raw_text}"}
            ],
            max_tokens=800
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"# Error generating PRD\n{e}"

def main():
    parser = argparse.ArgumentParser(description="Autonomous Spec Compiler")
    parser.add_argument("--input", type=str, required=True, help="Path to raw notes text file")
    parser.add_argument("--output", type=str, required=True, help="Path to output Markdown file")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"Error: File '{args.input}' not found.")
        sys.exit(1)
        
    with open(args.input, 'r', encoding='utf-8') as f:
        raw_text = f.read()
        
    print(f"[*] Loaded raw notes from '{args.input}'")
    print("[*] Compiling PRD via Agent...")
    
    prd_markdown = compile_prd(raw_text)
    
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(prd_markdown)
        
    print(f"[+] Successfully wrote formatted PRD to '{args.output}'")

if __name__ == "__main__":
    main()
