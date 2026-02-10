# Code Review Partner - GitHub Actions Bot

An AI-powered code review assistant that analyzes pull requests and provides contextual feedback using static analysis and LLM insights.

## Features

- **Static Analysis Integration**: Runs black, pylint, mypy, and bandit
- **LLM-Powered Review**: Uses OpenAI GPT models for contextual feedback
- **Pattern Learning**: Analyzes historical reviews to learn team preferences
- **GitHub Integration**: Automatically posts reviews as PR comments

## Setup

1. **Add Secrets to GitHub Repository**:
   - `OPENAI_API_KEY`: Your OpenAI API key
   - `GITHUB_TOKEN`: Automatically provided by GitHub Actions

2. **Copy Files to Your Repository**:
   ```bash
   mkdir -p .github/workflows scripts
   cp .github/workflows/code-review-partner.yml .github/workflows/
   cp scripts/code_review_agent.py scripts/
   cp scripts/review_history_analyzer.py scripts/
   cp requirements.txt .
   cp .pylintrc .
   ```

3. **Install Dependencies Locally (Optional)**:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

### Customizing the Workflow

Edit `.github/workflows/code-review-partner.yml` to:
- Adjust trigger conditions
- Change Python version
- Modify linter configurations

### Customizing the Agent

Edit `scripts/code_review_agent.py` to:
- Adjust LLM model (default: gpt-4-turbo-preview)
- Modify prompt engineering
- Add custom pattern checks

## Testing

To test locally:

```bash
# Set environment variables
export GITHUB_TOKEN=your_token
export OPENAI_API_KEY=your_key

# Run the agent (dry run)
python scripts/code_review_agent.py --repo "owner/repo" --pr 1
```

## How It Works

1. **Trigger**: Pull request opened or updated
2. **Static Analysis**: Runs standard Python linters
3. **Context Gathering**: Fetches PR details and changed files
4. **Pattern Analysis**: Checks for common issues (bare excepts, large functions, missing docs)
5. **LLM Review**: Generates contextual feedback using OpenAI
6. **Post Review**: Comments on the PR with findings

## Customization

### Adding New Pattern Checks

Edit the `analyze_code_patterns` method in `code_review_agent.py` to add custom checks:

```python
def analyze_code_patterns(self, changed_files: List[Dict]) -> List[str]:
    findings = []
    
    for file_info in changed_files:
        # Add your custom checks here
        if 'TODO' in (file_info.get('patch') or ''):
            findings.append(f"🔧 **{file_info['filename']}**: TODO comment found")
        
        # Check for hardcoded secrets
        if any(secret in (file_info.get('patch') or '').lower 
               for secret in ['password', 'api_key', 'secret']):
            findings.append(f"🔒 **{file_info['filename']}**: Possible hardcoded secret detected")
    
    return findings
```

### Adjusting LLM Prompt

Modify the `generate_llm_review` method to change the review focus or tone.

## Troubleshooting

### Common Issues

1. **Missing Dependencies**: Ensure all packages in `requirements.txt` are installed
2. **API Rate Limits**: The OpenAI API has usage limits
3. **GitHub Token Permissions**: Ensure the token has `pull_request` read/write access

### Logs

Check GitHub Actions logs for detailed error messages.

## Contributing

Feel free to submit issues and pull requests to improve the bot!
