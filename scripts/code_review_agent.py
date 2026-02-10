#!/usr/bin/env python3
"""
Code Review Partner Agent
Analyzes pull requests and provides contextual feedback.
"""

import os
import sys
import json
import subprocess
import argparse
from pathlib import Path
from typing import Dict, List, Any
import openai
from github import Github

class CodeReviewAgent:
    def __init__(self, github_token: str, openai_api_key: str):
        self.github = Github(github_token)
        self.openai_client = openai.OpenAI(api_key=openai_api_key)
        
    def get_pr_context(self, repo_name: str, pr_number: int) -> Dict[str, Any]:
        """Fetch PR details and changed files."""
        repo = self.github.get_repo(repo_name)
        pr = repo.get_pull(pr_number)
        
        # Get changed files
        files = pr.get_files
        changed_files = []
        
        for file in files:
            changed_files.append({
                'filename': file.filename,
                'status': file.status,
                'additions': file.additions,
                'deletions': file.deletions,
                'patch': file.patch
            })
        
        # Get recent commits for context
        commits = list(pr.get_commits)[-5:]  # Last 5 commits
        
        return {
            'title': pr.title,
            'description': pr.body or '',
            'author': pr.user.login,
            'changed_files': changed_files,
            'recent_commits': [c.commit.message for c in commits],
            'base_branch': pr.base.ref,
            'head_branch': pr.head.ref
        }
    
    def analyze_code_patterns(self, changed_files: List[Dict]) -> List[str]:
        """Analyze code for consistency with team patterns."""
        findings = []
        
        for file_info in changed_files:
            if not file_info['filename'].endswith('.py'):
                continue
                
            # Check for common Python patterns
            filename = file_info['filename']
            patch_content = file_info.get('patch') or ''
            
            # Example: Check for proper error handling
            if 'except:' in patch_content:
                findings.append(f"⚠️ **{filename}**: Bare 'except:' clause detected. Consider specifying exception types.")
            
            # Check for large functions
            if file_info['additions'] > 50:
                findings.append(f"📏 **{filename}**: Large change ({file_info['additions']}+ lines). Consider breaking into smaller functions.")
            
            # Check for missing docstrings in new functions
            if 'def ' in patch_content and '\"\"\"' not in patch_content:
                findings.append(f"📝 **{filename}**: New function(s) without docstrings. Consider adding documentation.")
        
        return findings
    
    def generate_llm_review(self, context: Dict[str, Any], findings: List[str]) -> str:
        """Use LLM to generate contextual review comments."""
        
        # Prepare prompt
        prompt = f"""You are a senior code reviewer analyzing a pull request.

Pull Request Title: {context['title']}
Description: {context['description']}
Author: {context['author']}
Base Branch: {context['base_branch']} -> Head Branch: {context['head_branch']}

Changed Files:
"""
        
        for file_info in context['changed_files']:
            prompt += f"- {file_info['filename']} (+{file_info['additions']}/-{file_info['deletions']})\n"
        
        prompt += f"""\nStatic Analysis Findings:
"""
        
        for finding in findings:
            prompt += f"- {finding}\n"
        
        prompt += """\nPlease provide a concise code review focusing on:
1. Architecture alignment with common patterns
2. Potential performance issues
3. Readability and maintainability
4. Test coverage considerations
5. Security implications

Be constructive and specific. Reference the changed files where applicable.
"""
        
        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": "You are a helpful, expert code reviewer who provides actionable feedback."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=1000
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"LLM analysis failed: {str(e)}\n\nStatic findings:\n" + "\n".join(findings)
    
    def run(self, repo_name: str, pr_number: int) -> str:
        """Main execution method."""
        print(f"Analyzing PR #{pr_number} in {repo_name}")
        
        # Get PR context
        context = self.get_pr_context(repo_name, pr_number)
        print(f"Found {len(context['changed_files'])} changed files")
        
        # Run pattern analysis
        findings = self.analyze_code_patterns(context['changed_files'])
        print(f"Generated {len(findings)} static findings")
        
        # Generate comprehensive review
        review = self.generate_llm_review(context, findings)
        
        return review


def main:
    parser = argparse.ArgumentParser(description='Code Review Partner Agent')
    parser.add_argument('--repo', required=True, help='GitHub repository (owner/repo)')
    parser.add_argument('--pr', type=int, required=True, help='Pull request number')
    parser.add_argument('--commit', help='Commit SHA')
    
    args = parser.parse_args
    
    # Get credentials from environment
    github_token = os.getenv('GITHUB_TOKEN')
    openai_api_key = os.getenv('OPENAI_API_KEY')
    
    if not github_token or not openai_api_key:
        print("Error: GITHUB_TOKEN and OPENAI_API_KEY must be set")
        sys.exit(1)
    
    # Run agent
    agent = CodeReviewAgent(github_token, openai_api_key)
    review = agent.run(args.repo, args.pr)
    
    # Write review to file
    with open('review-report.md', 'w') as f:
        f.write(review)
    
    print(f"Review written to review-report.md")

if __name__ == '__main__':
    main