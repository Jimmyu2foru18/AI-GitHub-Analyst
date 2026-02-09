import subprocess
import os
import sys

class AutoInstaller:
    def __init__(self, target_dir="./repos"):
        self.target_dir = target_dir
        if not os.path.exists(self.target_dir):
            os.makedirs(self.target_dir)

    def clone_repo(self, repo_url):
        """
        Clones the repository to the target directory.
        """
        repo_name = repo_url.split("/")[-1].replace(".git", "")
        repo_path = os.path.join(self.target_dir, repo_name)
        
        if os.path.exists(repo_path):
            print(f"Repository {repo_name} already exists at {repo_path}")
            return repo_path

        print(f"Cloning {repo_url} into {repo_path}...")
        try:
            subprocess.check_call(["git", "clone", repo_url, repo_path])
            return repo_path
        except subprocess.CalledProcessError as e:
            print(f"Failed to clone repository: {e}")
            return None

    def install_dependencies(self, repo_path):
        """
        Detects and attempts to install dependencies.
        """
        print(f"Checking for dependencies in {repo_path}...")
        
        # Check for requirements.txt (Python)
        req_file = os.path.join(repo_path, "requirements.txt")
        if os.path.exists(req_file):
            print("Found requirements.txt. Installing Python dependencies...")
            try:
                # In a real app, we should create a venv here. 
                # For this MVP, we'll install to the user's environment or a shared venv 
                # BUT this is dangerous. Let's just print what we WOuld do for safety 
                # unless we want to fully automate it.
                # Let's create a venv to be safe.
                venv_path = os.path.join(repo_path, ".venv")
                if sys.platform == "win32":
                    python_executable = os.path.join(venv_path, "Scripts", "python.exe")
                    pip_executable = os.path.join(venv_path, "Scripts", "pip.exe")
                else:
                    python_executable = os.path.join(venv_path, "bin", "python")
                    pip_executable = os.path.join(venv_path, "bin", "pip")

                print(f"Creating virtual environment at {venv_path}...")
                subprocess.check_call([sys.executable, "-m", "venv", venv_path])
                
                print(f"Installing dependencies using {pip_executable}...")
                subprocess.check_call([pip_executable, "install", "-r", req_file])
                
                return {"status": "success", "message": "Python dependencies installed in venv."}
            except Exception as e:
                return {"status": "error", "message": str(e)}

        # Check for package.json (Node.js)
        pkg_file = os.path.join(repo_path, "package.json")
        if os.path.exists(pkg_file):
            print("Found package.json. Installing Node.js dependencies...")
            try:
                subprocess.check_call(["npm", "install"], cwd=repo_path)
                return {"status": "success", "message": "Node.js dependencies installed."}
            except Exception as e:
                 return {"status": "error", "message": str(e)}

        return {"status": "skipped", "message": "No standard dependency file found."}

if __name__ == "__main__":
    # Test
    installer = AutoInstaller()
    # path = installer.clone_repo("https://github.com/octocat/Spoon-Knife.git")
    # if path:
    #     installer.install_dependencies(path)
