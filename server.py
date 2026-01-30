from mcp.server.fastmcp import FastMCP
from git import Repo

mcp = FastMCP("git-mcp")

repo = Repo(".")

@mcp.tool()
def git_status() -> str:
    """Get git status"""
    return repo.git.status()

@mcp.tool()
def git_diff() -> str:
    """Get git diff"""
    return repo.git.diff()

@mcp.tool()
def git_commits(limit: int = 5) -> str:
    """Show recent commits"""
    commits = list(repo.iter_commits("HEAD", max_count=limit))
    return "\n".join([f"{c.hexsha[:7]} {c.message}" for c in commits])

@mcp.tool()
def git_branch(name: str):
    """Create new branch"""
    repo.git.checkout("-b", name)
    return f"Created branch {name}"

if __name__ == "__main__":
    mcp.run()