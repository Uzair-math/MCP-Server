# Prompt Optimizer

A powerful prompt optimization tool that generates improved variants of your prompts using different styles and AI-powered optimization.

## Features

- **3 Optimization Styles**: Creative, Precise, and Fast
- **Prompt Scoring**: Evaluate the effectiveness of improved prompts
- **Groq LLM Integration**: AI-powered prompt optimization
- **MCP Server**: Model Context Protocol server for integration
- **Interactive Terminal**: User-friendly command-line interface

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/prompt-optimizer.git
cd prompt-optimizer

# Install dependencies
pip install groq python-dotenv
```

## Quick Start

### Interactive Mode
```bash
python main.py
```

### Demo Mode
```bash
python main.py demo
```

### MCP Server Mode
```bash
python main.py server
```

## Usage

### 1. Interactive Terminal

Run the interactive terminal to optimize prompts step-by-step:

```bash
python main.py
```

Choose from:
- **Option 1**: Optimize a prompt
- **Option 2**: Score a prompt
- **Option 3**: Use Groq LLM optimization
- **Option 4**: Run demo
- **Option 5**: Exit

### 2. Programmatic Usage

```python
from main import optimize_prompt, score_prompt, optimize_with_groq

# Optimize a prompt
variants = optimize_prompt("Write about AI", "creative")
print(variants)

# Score a prompt
score = score_prompt("Write about AI", "Craft a compelling narrative about AI")
print(score)

# Use Groq LLM
result = optimize_with_groq("Write about AI", "creative")
print(result)
```

## Optimization Styles

### Creative Style
Enhances prompts with descriptive adjectives and imaginative language.

**Example:**
- Input: "Write about AI"
- Output: 
  - "Craft a compelling narrative about artificial intelligence"
  - "Imagine you're an expert in this field. Write about AI"
  - "Write about AI in a way that captivates and inspires"

### Precise Style
Creates concise, focused variants by removing redundant words.

**Example:**
- Input: "Please write a very detailed explanation about machine learning"
- Output:
  - "Write a detailed explanation about machine learning"
  - "• Machine learning basics\n• Key algorithms\n• Applications"
  - "Write a detailed explanation about machine learning. Be specific and concise."

### Fast Style
Optimizes for quick processing by using shorter words and removing unnecessary phrases.

**Example:**
- Input: "Could you please elaborate on the comprehensive implementation?"
- Output:
  - "Explain the complete implementation"
  - "Elaborate on the comprehensive implementation"
  - "Quick response: Could you please elaborate on the comprehensive implementation?"

## Prompt Scoring

The scoring algorithm evaluates prompt improvements based on:

- **Length ratio** (40% weight)
- **Keyword preservation** (30% weight)
- **Clarity improvement** (30% weight)

**Score Interpretation:**
- 0.8+ : Excellent improvement
- 0.6-0.8 : Good improvement
- 0.4-0.6 : Moderate improvement
- <0.4 : Poor improvement

## Groq LLM Integration

The tool integrates with Groq's LLM for AI-powered prompt optimization.

### Setup

1. Get your Groq API key from [Groq Console](https://console.groq.com/)
2. Create a `.env` file in the project root:
   ```
   GROQ_API_KEY=your-actual-api-key
   ```

### Usage

```python
# Optimize with Groq
result = optimize_with_groq("Write about AI", "creative")
print(result)
```

## MCP Server

The tool includes a Model Context Protocol (MCP) server for integration with AI assistants.

### Available Tools

1. **optimize_prompt**: Generate 3 optimized variants
2. **score_prompt**: Evaluate prompt effectiveness
3. **groq_optimize**: AI-powered optimization

### Installation for Claude Desktop

```bash
mcp install main.py --name "Prompt Optimizer"
```

## Examples

### Basic Optimization

```python
from main import optimize_prompt

# Creative style
variants = optimize_prompt("Explain machine learning", "creative")
for i, variant in enumerate(variants, 1):
    print(f"Variant {i}: {variant}")
```

### Prompt Scoring

```python
from main import score_prompt

original = "Write about AI"
improved = "Craft a compelling narrative about artificial intelligence"
score = score_prompt(original, improved)
print(f"Score: {score:.3f}")
```

### Groq Integration

```python
from main import optimize_with_groq

result = optimize_with_groq("Write about AI", "creative")
print(f"Groq optimized: {result}")
```

## API Reference

### `optimize_prompt(raw_prompt: str, style: str) -> List[str]`

Generate 3 optimized variants of a prompt.

**Parameters:**
- `raw_prompt`: The original prompt to optimize
- `style`: One of 'creative', 'precise', or 'fast'

**Returns:**
- List of 3 optimized variants

### `score_prompt(raw_prompt: str, improved_prompt: str) -> float`

Evaluate the effectiveness of an improved prompt.

**Parameters:**
- `raw_prompt`: The original prompt
- `improved_prompt`: The optimized version

**Returns:**
- Score between 0.0 and 1.0

### `optimize_with_groq(raw_prompt: str, style: str) -> str`

Use Groq LLM to optimize a prompt.

**Parameters:**
- `raw_prompt`: The original prompt
- `style`: Optimization style

**Returns:**
- AI-optimized prompt

## Configuration

### Environment Variables

- `GROQ_API_KEY`: Your Groq API key (required for Groq integration)

### Default API Key

The tool includes a default API key for testing. For production use, set your own key in the `.env` file.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [Groq](https://groq.com/) for LLM integration
- [Model Context Protocol](https://modelcontextprotocol.io/) for MCP implementation

## Support

If you encounter any issues or have questions, please open an issue on GitHub.

---

**Made with ❤️ for better prompt engineering** 