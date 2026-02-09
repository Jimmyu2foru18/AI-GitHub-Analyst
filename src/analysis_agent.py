import dspy
import os
from dotenv import load_dotenv

load_dotenv()

class RepoSummarizer(dspy.Module):
    """
    Summarizes a repository based on its README content and file structure.
    """
    def __init__(self):
        super().__init__()
        self.summarize_readme = dspy.Predict("readme_content -> summary")
        self.explain_codebase = dspy.ChainOfThought("file_structure, summary -> detailed_explanation")

    def forward(self, readme_content, file_structure):
        # 1. Summarize the README
        summary_result = self.summarize_readme(readme_content=readme_content)
        summary = summary_result.summary

        # 2. Provide a detailed explanation based on file structure and README summary
        explanation_result = self.explain_codebase(file_structure=file_structure, summary=summary)
        
        return dspy.Prediction(
            summary=summary,
            detailed_explanation=explanation_result.detailed_explanation
        )

# Mock function to interact with this agent
def analyze_repo_content(readme_content, file_list):
    """
    Main entry point for analyzing repository content.
    """
    # Initialize LLM (Ensure this is configured in app.py or main entry)
    # dspy.settings.configure(lm=dspy.OpenAI(model='gpt-3.5-turbo'))
    
    agent = RepoSummarizer()
    result = agent(readme_content=readme_content, file_structure=str(file_list))
    return {
        "summary": result.summary,
        "explanation": result.detailed_explanation
    }
