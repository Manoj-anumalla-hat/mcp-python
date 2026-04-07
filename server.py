from mcp.server.fastmcp import FastMCP
from git import Repo, InvalidGitRepositoryError
from github import Github
from dotenv import load_dotenv
import os

load_dotenv()

mcp = FastMCP("git-mcp")

# Git repo
try:
    repo = Repo(".", search_parent_directories=True)
except InvalidGitRepositoryError:
    repo = Repo.init(".")

# GitHub
gh = Github(os.getenv("GITHUB_TOKEN"))
gh_repo = gh.get_repo(os.getenv("GITHUB_REPO"))

@mcp.tool()
def git_status() -> str:
    return repo.git.status()

@mcp.tool()
def git_commits(limit: int = 5) -> str:
    commits = list(repo.iter_commits("HEAD", max_count=limit))
    return "\n".join([f"{c.hexsha[:7]} {c.message}" for c in commits])

@mcp.tool()
def github_prs() -> str:
    """List open PRs"""
    prs = gh_repo.get_pulls(state="open")
    return "\n".join([f"#{p.number} {p.title}" for p in prs])

@mcp.tool()
def github_pr_details(number: int) -> str:
    """Get PR details"""
    pr = gh_repo.get_pull(number)
    return f"""
Title: {pr.title}
Author: {pr.user.login}
State: {pr.state}
Created: {pr.created_at}
URL: {pr.html_url}
Commits: {pr.commits}
Additions: {pr.additions}
Deletions: {pr.deletions}
"""

if __name__ == "__main__":
    mcp.run()