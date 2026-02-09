import os
import dspy
from github import Github
from dotenv import load_dotenv

load_dotenv()

class QueryRefiner(dspy.Module):
    """
    Refines a natural language query into a set of search terms optimized for GitHub search.
    """
    def __init__(self):
        super().__init__()
        self.generate_terms = dspy.ChainOfThought("user_query -> github_search_query")

    def forward(self, user_query):
        return self.generate_terms(user_query=user_query)

class GitHubSearcher:
    def __init__(self, token=None):
        self.token = token or os.getenv("GITHUB_TOKEN")
        if not self.token:
            print("Warning: GITHUB_TOKEN not found in environment variables.")
        self.g = Github(self.token)

    def search(self, query, limit=5):
        """
        Searches GitHub for repositories based on a query.
        """
        print(f"Searching GitHub for: {query}")
        try:
            repositories = self.g.search_repositories(query=query)
            results = []
            for i, repo in enumerate(repositories):
                if i >= limit:
                    break
                results.append({
                    "name": repo.name,
                    "full_name": repo.full_name,
                    "html_url": repo.html_url,
                    "description": repo.description,
                    "stars": repo.stargazers_count,
                    "language": repo.language,
                    "clone_url": repo.clone_url
                })
            return results
        except Exception as e:
            print(f"Error searching GitHub: {e}")
            return []

if __name__ == "__main__":
    # Example usage
    # dspy.settings.configure(lm=dspy.OpenAI(model='gpt-3.5-turbo')) # Configure DSPy before use
    searcher = GitHubSearcher()
    # results = searcher.search("machine learning agents")
    # print(results)
