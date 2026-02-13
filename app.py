from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    github_url = request.form["github_url"]
    username = github_url.rstrip("/").split("/")[-1]

    # Fetch user data
    user_api = f"https://api.github.com/users/{username}"
    user_response = requests.get(user_api)

    if user_response.status_code != 200:
        return "Invalid GitHub Profile"

    user_data = user_response.json()
    public_repos = user_data.get("public_repos", 0)

    # Fetch repositories
    repos_api = f"https://api.github.com/users/{username}/repos"
    repos_response = requests.get(repos_api)
    repos = repos_response.json()

    readme_count = 0
    total_commits = 0

    # Count README and commits for each repo
    for repo in repos:
        # README check
        readme_url = f"https://api.github.com/repos/{username}/{repo['name']}/readme"
        readme_response = requests.get(readme_url)
        if readme_response.status_code == 200:
            readme_count += 1

        # Commits count
        commits_url = f"https://api.github.com/repos/{username}/{repo['name']}/commits"
        commits_response = requests.get(commits_url)
        if commits_response.status_code == 200:
            total_commits += len(commits_response.json())

    # ---- SCORING ----
    documentation_score = round((readme_count / public_repos) * 20, 2) if public_repos > 0 else 0
    repo_score = 20 if public_repos >= 5 else round((public_repos / 5) * 20, 2)

    # Commit scoring
    if total_commits >= 50:
        commit_score = 20
    elif total_commits >= 20:
        commit_score = 15
    elif total_commits >= 5:
        commit_score = 10
    elif total_commits > 0:
        commit_score = 5
    else:
        commit_score = 0

    score = round(documentation_score + repo_score + commit_score, 2)

    # ---- PROFILE TIER ----
    if score >= 50:
        profile_tier = "🔥 Elite GitHub Profile"
    elif score >= 35:
        profile_tier = "🟢 Strong Candidate"
    elif score >= 20:
        profile_tier = "🟡 Developing Developer"
    else:
        profile_tier = "🔴 Needs Serious Improvement"

    # ---- RECRUITER ANALYSIS ----
    red_flags = []
    strengths = []
    suggestions = []

    # Documentation check
    if readme_count < public_repos:
        red_flags.append("Multiple repositories lack README files. Recruiters may perceive this as weak project communication.")
    else:
        strengths.append("All repositories include documentation. Strong communication signal.")

    # Repo depth
    if public_repos < 3:
        red_flags.append("Very few public repositories. Limited visibility into technical depth.")
    elif public_repos >= 5:
        strengths.append("Healthy number of repositories showing consistency and engagement.")

    # Documentation quality
    if documentation_score < 10:
        suggestions.append("Enhance README files with problem statement, architecture overview, tech stack, and measurable impact.")
    else:
        strengths.append("Documentation coverage is recruiter-friendly.")

    if public_repos == 0:
        red_flags.append("No public repositories found. Profile does not demonstrate technical ability.")

    # General improvement tips
    suggestions.append("Pin 3–4 high-quality projects that best represent your technical strengths.")
    suggestions.append("Add measurable outcomes (e.g., reduced latency by 30%, handled 5k+ users).")

    return render_template(
        "result.html",
        score=score,
        username=username,
        public_repos=public_repos,
        readme_count=readme_count,
        documentation_score=documentation_score,
        repo_score=repo_score,
        red_flags=red_flags,
        strengths=strengths,
        suggestions=suggestions,
        total_commits=total_commits,
        commit_score=commit_score,
        profile_tier=profile_tier
    )


if __name__ == "__main__":
    app.run(debug=True)
