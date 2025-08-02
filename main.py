#!/usr/bin/env python3

import asyncio
import json
import sys
import re
import os
from typing import List, Literal, Dict, Any

try:
    from groq import Groq
except ImportError:
    class Groq:
        def __init__(self, api_key=None):
            self.api_key = api_key
        class chat:
            class completions:
                @staticmethod
                def create(*args, **kwargs):
                    raise ImportError("groq package not installed. Run: pip install groq")

try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv(*args, **kwargs):
        pass

def load_environment():
    api_key = None
    try:
        load_dotenv()
        api_key = os.getenv('GROQ_API_KEY')
        if not api_key:
            load_dotenv('.env')
            api_key = os.getenv('GROQ_API_KEY')
        if not api_key and os.path.exists('.env'):
            encodings = ['utf-8', 'utf-8-sig', 'latin-1', 'cp1252']
            for encoding in encodings:
                try:
                    with open('.env', 'r', encoding=encoding) as f:
                        for line in f:
                            line = line.strip()
                            if line.startswith('GROQ_API_KEY='):
                                api_key = line.split('=', 1)[1]
                                os.environ['GROQ_API_KEY'] = api_key
                                break
                        if api_key:
                            break
                except UnicodeDecodeError:
                    continue
        if not api_key:
            api_key = os.getenv('GROQ_API_KEY')
    except Exception as e:
        print(f"Warning: Error loading .env file: {e}")
    
    if not api_key:
        api_key = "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"
        os.environ['GROQ_API_KEY'] = api_key
        print("Using default API key. Please set GROQ_API_KEY in .env file for production use.")
    else:
        print("GROQ_API_KEY loaded successfully from .env file")
    
    return api_key

GROQ_API_KEY = load_environment()

def optimize_prompt(raw_prompt: str, style: Literal['creative', 'precise', 'fast']) -> List[str]:
    if not isinstance(raw_prompt, str):
        raise TypeError("raw_prompt must be a string")
    if not isinstance(style, str) or style not in ['creative', 'precise', 'fast']:
        raise TypeError("style must be one of: 'creative', 'precise', 'fast'")
    
    raw_prompt = raw_prompt.strip()
    if not raw_prompt:
        return ["", "", ""]
    
    sentences = re.split(r'[.!?]+', raw_prompt)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    if style == 'creative':
        return _create_creative_variants(raw_prompt, sentences)
    elif style == 'precise':
        return _create_precise_variants(raw_prompt, sentences)
    else:
        return _create_fast_variants(raw_prompt, sentences)

def _create_creative_variants(raw_prompt: str, sentences: List[str]) -> List[str]:
    if not sentences:
        return [raw_prompt, raw_prompt, raw_prompt]
    
    enhanced_words = {
        'write': 'craft a compelling',
        'create': 'design an innovative',
        'explain': 'elaborate on the fascinating',
        'describe': 'paint a vivid picture of',
        'analyze': 'dive deep into the intricate',
        'help': 'assist with the remarkable',
        'show': 'demonstrate the extraordinary',
        'tell': 'share the captivating'
    }
    
    variant1 = raw_prompt
    for word, replacement in enhanced_words.items():
        if word in variant1.lower():
            variant1 = re.sub(rf'\b{word}\b', replacement, variant1, flags=re.IGNORECASE)
            break
    
    variant2 = "Imagine you're an expert in this field. " + raw_prompt
    variant3 = raw_prompt + ". in a way that captivates and inspires"
    
    return [variant1, variant2, variant3]

def _create_precise_variants(raw_prompt: str, sentences: List[str]) -> List[str]:
    if not sentences:
        return [raw_prompt, raw_prompt, raw_prompt]
    
    redundant_patterns = [
        (r'\bvery\s+', ''),
        (r'\bquite\s+', ''),
        (r'\breally\s+', ''),
        (r'\bactually\s+', ''),
        (r'\bjust\s+', ''),
        (r'\bsimply\s+', ''),
        (r'\bkind of\s+', ''),
        (r'\bsort of\s+', '')
    ]
    
    variant1 = raw_prompt
    for pattern, replacement in redundant_patterns:
        variant1 = re.sub(pattern, replacement, variant1, flags=re.IGNORECASE)
    
    if len(sentences) > 1:
        variant2 = "• " + "\n• ".join(sentences)
    else:
        variant2 = raw_prompt
    
    variant3 = raw_prompt + " Be specific and concise."
    
    return [variant1, variant2, variant3]

def _create_fast_variants(raw_prompt: str, sentences: List[str]) -> List[str]:
    if not sentences:
        return [raw_prompt, raw_prompt, raw_prompt]
    
    short_synonyms = {
        'utilize': 'use',
        'implement': 'use',
        'demonstrate': 'show',
        'illustrate': 'show',
        'elaborate': 'explain',
        'comprehensive': 'complete',
        'subsequently': 'then',
        'furthermore': 'also',
        'additionally': 'also',
        'nevertheless': 'but'
    }
    
    variant1 = raw_prompt
    for long_word, short_word in short_synonyms.items():
        variant1 = re.sub(rf'\b{long_word}\b', short_word, variant1, flags=re.IGNORECASE)
    
    variant2 = raw_prompt
    variant2 = re.sub(r'\bplease\s+', '', variant2, flags=re.IGNORECASE)
    variant2 = re.sub(r'\bcould you\s+', '', variant2, flags=re.IGNORECASE)
    variant2 = re.sub(r'\bwould you\s+', '', variant2, flags=re.IGNORECASE)
    
    variant3 = "Quick response: " + raw_prompt
    
    return [variant1, variant2, variant3]

def score_prompt(raw_prompt: str, improved_prompt: str) -> float:
    if not isinstance(raw_prompt, str) or not isinstance(improved_prompt, str):
        raise TypeError("Both raw_prompt and improved_prompt must be strings")
    
    if not raw_prompt.strip():
        return 0.0 if improved_prompt.strip() else 1.0
    
    if not improved_prompt.strip():
        return 0.0
    
    raw_prompt = raw_prompt.strip()
    improved_prompt = improved_prompt.strip()
    
    raw_length = len(raw_prompt.split())
    improved_length = len(improved_prompt.split())
    
    if raw_length == 0:
        length_score = 1.0
    else:
        length_ratio = improved_length / raw_length
        if length_ratio <= 0.5:
            length_score = 0.3
        elif length_ratio <= 0.8:
            length_score = 1.0
        elif length_ratio <= 1.2:
            length_score = 0.8
        else:
            length_score = 0.4
    
    raw_words = set(re.findall(r'\b\w+\b', raw_prompt.lower()))
    improved_words = set(re.findall(r'\b\w+\b', improved_prompt.lower()))
    
    if not raw_words:
        keyword_score = 1.0
    else:
        intersection = raw_words.intersection(improved_words)
        union = raw_words.union(improved_words)
        keyword_score = len(intersection) / len(union) if union else 0.0
    
    redundant_patterns = [
        r'\bvery\s+', r'\bquite\s+', r'\breally\s+', r'\bactually\s+',
        r'\bjust\s+', r'\bsimply\s+', r'\bkind of\s+', r'\bsort of\s+',
        r'\bplease\s+', r'\bcould you\s+', r'\bwould you\s+'
    ]
    
    raw_redundant = sum(len(re.findall(pattern, raw_prompt, re.IGNORECASE)) 
                       for pattern in redundant_patterns)
    improved_redundant = sum(len(re.findall(pattern, improved_prompt, re.IGNORECASE)) 
                            for pattern in redundant_patterns)
    
    if raw_redundant == 0:
        clarity_score = 1.0 if improved_redundant == 0 else 0.7
    else:
        improvement_ratio = (raw_redundant - improved_redundant) / raw_redundant
        clarity_score = max(0.0, min(1.0, 0.5 + improvement_ratio * 0.5))
    
    final_score = (length_score * 0.4 + keyword_score * 0.3 + clarity_score * 0.3)
    return round(final_score, 3)

def get_groq_client():
    api_key = GROQ_API_KEY
    if not api_key:
        raise ValueError("GROQ_API_KEY environment variable not set. Please check your .env file.")
    return Groq(api_key=api_key)

def query_groq_llm(prompt: str, model: str = "llama3-8b-8192") -> str:
    try:
        client = get_groq_client()
        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model=model,
            temperature=0.7,
            max_tokens=1024
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error querying Groq LLM: {str(e)}"

def optimize_with_groq(raw_prompt: str, style: str) -> str:
    optimization_prompt = f"""
    Optimize the following prompt in a {style} style. 
    Make it more {style} while maintaining the core meaning.
    
    Original prompt: {raw_prompt}
    
    Provide only the optimized version:
    """
    
    return query_groq_llm(optimization_prompt)

class PromptOptimizerMCPServer:
    def __init__(self):
        self.name = "prompt-optimizer"
        
    async def handle_request(self, request: Dict[str, Any]) -> Dict[str, Any]:
        method = request.get("method")
        params = request.get("params", {})
        request_id = request.get("id")
        
        if method == "initialize":
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": self.name, "version": "1.0.0"}
                }
            }
        
        elif method == "tools/list":
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": {
                    "tools": [
                        {
                            "name": "optimize_prompt",
                            "description": "Generate 3 optimized variants of the raw LLM prompt in the specified style.",
                            "inputSchema": {
                                "type": "object",
                                "properties": {
                                    "raw_prompt": {"type": "string", "description": "The original prompt to optimize"},
                                    "style": {
                                        "type": "string", 
                                        "enum": ["creative", "precise", "fast"],
                                        "description": "The optimization style"
                                    }
                                },
                                "required": ["raw_prompt", "style"]
                            }
                        },
                        {
                            "name": "score_prompt",
                            "description": "Evaluate the effectiveness of an improved prompt relative to the original.",
                            "inputSchema": {
                                "type": "object",
                                "properties": {
                                    "raw_prompt": {"type": "string", "description": "The original prompt"},
                                    "improved_prompt": {"type": "string", "description": "The optimized version to evaluate"}
                                },
                                "required": ["raw_prompt", "improved_prompt"]
                            }
                        },
                        {
                            "name": "groq_optimize",
                            "description": "Use Groq LLM to optimize a prompt.",
                            "inputSchema": {
                                "type": "object",
                                "properties": {
                                    "raw_prompt": {"type": "string", "description": "The original prompt to optimize"},
                                    "style": {
                                        "type": "string", 
                                        "enum": ["creative", "precise", "fast"],
                                        "description": "The optimization style"
                                    }
                                },
                                "required": ["raw_prompt", "style"]
                            }
                        }
                    ]
                }
            }
        
        elif method == "tools/call":
            tool_name = params.get("name")
            arguments = params.get("arguments", {})
            
            if tool_name == "optimize_prompt":
                result = optimize_prompt(arguments["raw_prompt"], arguments["style"])
                return {"jsonrpc": "2.0", "id": request_id, "result": {"content": result}}
            
            elif tool_name == "score_prompt":
                result = score_prompt(arguments["raw_prompt"], arguments["improved_prompt"])
                return {"jsonrpc": "2.0", "id": request_id, "result": {"content": result}}
            
            elif tool_name == "groq_optimize":
                result = optimize_with_groq(arguments["raw_prompt"], arguments["style"])
                return {"jsonrpc": "2.0", "id": request_id, "result": {"content": result}}
            
            else:
                return {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "error": {"code": -32601, "message": f"Method not found: {tool_name}"}
                }
        
        else:
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "error": {"code": -32601, "message": f"Method not found: {method}"}
            }
    
    async def run(self):
        while True:
            try:
                line = await asyncio.get_event_loop().run_in_executor(None, sys.stdin.readline)
                if not line:
                    break
                
                request = json.loads(line.strip())
                response = await self.handle_request(request)
                print(json.dumps(response), flush=True)
                
            except Exception as e:
                error_response = {
                    "jsonrpc": "2.0",
                    "id": request.get("id") if 'request' in locals() else None,
                    "error": {"code": -32603, "message": f"Internal error: {str(e)}"}
                }
                print(json.dumps(error_response), flush=True)

def get_user_input(prompt: str) -> str:
    return input(prompt).strip()

def show_menu():
    print("\n" + "="*60)
    print("PROMPT OPTIMIZER - INTERACTIVE TERMINAL")
    print("="*60)
    print("1. Optimize a prompt")
    print("2. Score a prompt")
    print("3. Use Groq LLM optimization")
    print("4. Run demo")
    print("5. Exit")
    print("="*60)

def interactive_optimize():
    print("\nPROMPT OPTIMIZATION")
    print("-" * 30)
    
    raw_prompt = get_user_input("Enter your prompt: ")
    if not raw_prompt:
        print("No prompt entered!")
        return
    
    print("\nAvailable styles:")
    print("1. Creative - Enhanced with descriptive adjectives")
    print("2. Precise - Concise and focused")
    print("3. Fast - Optimized for quick processing")
    
    style_choice = get_user_input("Choose style (1-3): ")
    style_map = {"1": "creative", "2": "precise", "3": "fast"}
    
    if style_choice not in style_map:
        print("Invalid choice! Using 'precise' style.")
        style = "precise"
    else:
        style = style_map[style_choice]
    
    print(f"\nOptimizing with {style} style...")
    variants = optimize_prompt(raw_prompt, style)
    
    print(f"\nOptimized variants:")
    for i, variant in enumerate(variants, 1):
        print(f"  Variant {i}: {variant}")
    
    print(f"\nScores:")
    for i, variant in enumerate(variants, 1):
        score = score_prompt(raw_prompt, variant)
        print(f"  Variant {i}: {score:.3f}")

def interactive_score():
    print("\nPROMPT SCORING")
    print("-" * 30)
    
    raw_prompt = get_user_input("Enter original prompt: ")
    if not raw_prompt:
        print("No prompt entered!")
        return
    
    improved_prompt = get_user_input("Enter improved prompt: ")
    if not improved_prompt:
        print("No improved prompt entered!")
        return
    
    score = score_prompt(raw_prompt, improved_prompt)
    print(f"\nScore: {score:.3f}")
    
    if score >= 0.8:
        print("Excellent improvement!")
    elif score >= 0.6:
        print("Good improvement!")
    elif score >= 0.4:
        print("Moderate improvement")
    else:
        print("Poor improvement")

def interactive_groq():
    print("\nGROQ LLM OPTIMIZATION")
    print("-" * 30)
    
    raw_prompt = get_user_input("Enter your prompt: ")
    if not raw_prompt:
        print("No prompt entered!")
        return
    
    print("\nAvailable styles:")
    print("1. Creative")
    print("2. Precise")
    print("3. Fast")
    
    style_choice = get_user_input("Choose style (1-3): ")
    style_map = {"1": "creative", "2": "precise", "3": "fast"}
    
    if style_choice not in style_map:
        print("Invalid choice! Using 'precise' style.")
        style = "precise"
    else:
        style = style_map[style_choice]
    
    print(f"\nOptimizing with Groq LLM ({style} style)...")
    try:
        result = optimize_with_groq(raw_prompt, style)
        print(f"\nGroq optimized prompt:")
        print(f"  {result}")
        
        score = score_prompt(raw_prompt, result)
        print(f"\nScore: {score:.3f}")
        
    except Exception as e:
        print(f"Error: {e}")
        print("Tip: Make sure your .env file contains: GROQ_API_KEY=your-actual-api-key")

def run_interactive():
    while True:
        show_menu()
        choice = get_user_input("Enter your choice (1-5): ")
        
        if choice == "1":
            interactive_optimize()
        elif choice == "2":
            interactive_score()
        elif choice == "3":
            interactive_groq()
        elif choice == "4":
            run_demo()
        elif choice == "5":
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice! Please enter 1-5.")
        
        input("\nPress Enter to continue...")

def demo_optimize_prompt():
    print("PROMPT OPTIMIZATION DEMO")
    print("=" * 50)
    
    test_prompt = "Please write a very detailed explanation about machine learning and artificial intelligence"
    print(f"Original prompt: {test_prompt}")
    print()
    
    for style in ['creative', 'precise', 'fast']:
        print(f"{style.upper()} STYLE:")
        variants = optimize_prompt(test_prompt, style)
        for i, variant in enumerate(variants, 1):
            print(f"  Variant {i}: {variant}")
        print()

def demo_score_prompt():
    print("PROMPT SCORING DEMO")
    print("=" * 50)
    
    test_cases = [
        {
            "raw": "Please write a very detailed explanation about machine learning",
            "improved": "Write an explanation about machine learning",
            "description": "Improved (shorter, removes redundant words)"
        },
        {
            "raw": "Write about AI",
            "improved": "Please write a very detailed and comprehensive explanation about artificial intelligence",
            "description": "Worse (longer, adds redundant words)"
        },
        {
            "raw": "Write about artificial intelligence and machine learning",
            "improved": "Write about AI and ML",
            "description": "Similar (shorter but maintains keywords)"
        }
    ]
    
    for case in test_cases:
        score = score_prompt(case["raw"], case["improved"])
        print(f"Original: {case['raw']}")
        print(f"Improved: {case['improved']}")
        print(f"Score: {score:.3f} - {case['description']}")
        print()

def demo_groq_integration():
    print("GROQ LLM INTEGRATION DEMO")
    print("=" * 50)
    
    test_prompt = "Write about artificial intelligence"
    
    try:
        groq_result = optimize_with_groq(test_prompt, "creative")
        print(f"Original: {test_prompt}")
        print(f"Groq Creative: {groq_result}")
        print()
        
        direct_result = query_groq_llm("Explain machine learning in simple terms")
        print(f"Direct Groq Query: {direct_result}")
        
    except Exception as e:
        print(f"Groq integration error: {e}")
        print("Make sure GROQ_API_KEY is set in .env file")

def demo_integration():
    print("INTEGRATION DEMO")
    print("=" * 50)
    
    test_prompt = "Please write a very detailed explanation about machine learning"
    print(f"Original: {test_prompt}")
    print()
    
    for style in ['creative', 'precise', 'fast']:
        print(f"Style: {style}")
        variants = optimize_prompt(test_prompt, style)
        for i, variant in enumerate(variants, 1):
            score = score_prompt(test_prompt, variant)
            print(f"  Variant {i} (Score: {score:.3f}): {variant}")
        print()

async def run_mcp_server():
    server = PromptOptimizerMCPServer()
    await server.run()

def run_demo():
    print("PROMPT OPTIMIZER - ALL-IN-ONE DEMO")
    print("=" * 60)
    print()
    
    try:
        demo_optimize_prompt()
        demo_score_prompt()
        demo_integration()
        demo_groq_integration()
        print("All demos completed successfully!")
        
    except Exception as e:
        print(f"Error during demo: {e}")

def main():
    if len(sys.argv) > 1:
        if sys.argv[1] == "server":
            asyncio.run(run_mcp_server())
        elif sys.argv[1] == "demo":
            run_demo()
        else:
            print("Usage: python main.py [server|demo]")
            print("  server - Run MCP server")
            print("  demo   - Run demo")
            print("  (no args) - Run interactive terminal")
    else:
        run_interactive()

if __name__ == "__main__":
    main() 