import json
from collections import Counter
from datetime import datetime
from pathlib import Path

SAMPLE_REPOSITORIES = [
    {"name": "talentmetric", "language": "JavaScript", "stars": 6, "forks": 2, "commits": 34, "has_readme": True, "has_live_demo": False, "last_updated": "2026-05-20"},
    {"name": "aetherweather", "language": "JavaScript", "stars": 4, "forks": 1, "commits": 27, "has_readme": True, "has_live_demo": False, "last_updated": "2026-05-22"},
    {"name": "student-performance-sql-analysis", "language": "SQL", "stars": 3, "forks": 1, "commits": 18, "has_readme": True, "has_live_demo": False, "last_updated": "2026-05-19"},
    {"name": "internship-analytics-sql", "language": "SQL", "stars": 3, "forks": 1, "commits": 16, "has_readme": True, "has_live_demo": False, "last_updated": "2026-05-18"},
    {"name": "fake-job-detector-python", "language": "Python", "stars": 5, "forks": 2, "commits": 23, "has_readme": True, "has_live_demo": False, "last_updated": "2026-05-21"},
    {"name": "study-data-analyzer-python", "language": "Python", "stars": 4, "forks": 1, "commits": 20, "has_readme": True, "has_live_demo": False, "last_updated": "2026-05-17"}
]

def calculate_profile_score(repositories):
    total_repos = len(repositories)
    total_stars = sum(repo["stars"] for repo in repositories)
    total_commits = sum(repo["commits"] for repo in repositories)
    readme_count = sum(1 for repo in repositories if repo["has_readme"])
    language_count = len(set(repo["language"] for repo in repositories))

    score = 0
    score += min(total_repos * 8, 30)
    score += min(total_stars * 2, 20)
    score += min(total_commits // 5, 20)
    score += min(readme_count * 4, 15)
    score += min(language_count * 5, 15)
    return min(score, 100)

def analyze_profile(repositories):
    language_distribution = Counter(repo["language"] for repo in repositories)
    total_repos = len(repositories)
    total_stars = sum(repo["stars"] for repo in repositories)
    total_forks = sum(repo["forks"] for repo in repositories)
    total_commits = sum(repo["commits"] for repo in repositories)
    profile_score = calculate_profile_score(repositories)
    top_repo = max(repositories, key=lambda repo: repo["stars"])

    recommendations = []
    if total_repos < 6:
        recommendations.append("Add more repositories to show consistency.")
    if len(language_distribution) < 3:
        recommendations.append("Add projects in more than two technologies.")
    if any(not repo["has_readme"] for repo in repositories):
        recommendations.append("Add professional README files to all repositories.")
    if not any(repo["has_live_demo"] for repo in repositories):
        recommendations.append("Add at least one live demo link for a frontend project.")
    if total_commits < 50:
        recommendations.append("Increase commit history by improving projects step by step.")
    if not recommendations:
        recommendations.append("Profile has a strong base. Focus on screenshots and pinned repositories.")

    return {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "total_repositories": total_repos,
        "total_stars": total_stars,
        "total_forks": total_forks,
        "total_commits": total_commits,
        "profile_score": profile_score,
        "top_repository": top_repo,
        "language_distribution": dict(language_distribution),
        "repositories": repositories,
        "recommendations": recommendations
    }

def print_report(report):
    print("\\nGitHub Profile Analyzer")
    print("=" * 38)
    print(f"Generated at: {report['generated_at']}")
    print(f"Profile score: {report['profile_score']}/100")
    print(f"Total repositories: {report['total_repositories']}")
    print(f"Total stars: {report['total_stars']}")
    print(f"Total forks: {report['total_forks']}")
    print(f"Total commits: {report['total_commits']}")
    print(f"Top repository: {report['top_repository']['name']}")

    print("\\nLanguage distribution:")
    for language, count in report["language_distribution"].items():
        percentage = round((count / report["total_repositories"]) * 100, 2)
        print(f"- {language}: {count} repositories ({percentage}%)")

    print("\\nRecommendations:")
    for recommendation in report["recommendations"]:
        print(f"- {recommendation}")

def generate_html_report(report):
    language_cards = ""
    for language, count in report["language_distribution"].items():
        percentage = round((count / report["total_repositories"]) * 100, 2)
        language_cards += (
            '<div class="mini-card">'
            f'<span>{language}</span>'
            f'<strong>{count}</strong>'
            f'<small>{percentage}% of repositories</small>'
            '</div>'
        )

    repo_rows = ""
    for repo in report["repositories"]:
        readme = "Yes" if repo["has_readme"] else "No"
        demo = "Yes" if repo["has_live_demo"] else "No"
        repo_rows += (
            "<tr>"
            f"<td>{repo['name']}</td>"
            f"<td>{repo['language']}</td>"
            f"<td>{repo['stars']}</td>"
            f"<td>{repo['forks']}</td>"
            f"<td>{repo['commits']}</td>"
            f"<td>{readme}</td>"
            f"<td>{demo}</td>"
            f"<td>{repo['last_updated']}</td>"
            "</tr>"
        )

    recommendations = "".join(f"<li>{item}</li>" for item in report["recommendations"])

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>GitHub Profile Analyzer Report</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <main class="page">
        <section class="hero">
            <div>
                <span class="badge">Developer Analytics</span>
                <h1>GitHub Profile Analyzer</h1>
                <p>Portfolio health report generated from repository metrics such as languages, stars, forks, commits, README coverage and project consistency.</p>
            </div>
            <div class="score-card">
                <span>Profile Score</span>
                <strong>{report['profile_score']}/100</strong>
                <small>Generated at {report['generated_at']}</small>
            </div>
        </section>

        <section class="stats">
            <div><span>Total Repositories</span><strong>{report['total_repositories']}</strong></div>
            <div><span>Total Stars</span><strong>{report['total_stars']}</strong></div>
            <div><span>Total Forks</span><strong>{report['total_forks']}</strong></div>
            <div><span>Total Commits</span><strong>{report['total_commits']}</strong></div>
        </section>

        <section class="panel">
            <div class="panel-title">
                <h2>Language Distribution</h2>
                <span>Technology Diversity</span>
            </div>
            <div class="language-grid">{language_cards}</div>
        </section>

        <section class="panel">
            <div class="panel-title">
                <h2>Repository Breakdown</h2>
                <span>Project Metrics</span>
            </div>
            <div class="table-wrap">
                <table>
                    <thead>
                        <tr>
                            <th>Repository</th><th>Language</th><th>Stars</th><th>Forks</th><th>Commits</th><th>README</th><th>Demo</th><th>Updated</th>
                        </tr>
                    </thead>
                    <tbody>{repo_rows}</tbody>
                </table>
            </div>
        </section>

        <section class="panel">
            <div class="panel-title">
                <h2>Recommendations</h2>
                <span>Next Steps</span>
            </div>
            <ul class="recommendations">{recommendations}</ul>
        </section>
    </main>
</body>
</html>"""
    Path("report.html").write_text(html, encoding="utf-8")

def save_json_report(report):
    Path("profile_report.json").write_text(json.dumps(report, indent=4), encoding="utf-8")

def main():
    report = analyze_profile(SAMPLE_REPOSITORIES)
    print_report(report)
    save_json_report(report)
    generate_html_report(report)
    print("\\nFiles created:")
    print("- profile_report.json")
    print("- report.html")
    print("\\nOpen report.html in your browser to view the modern dashboard.")

if __name__ == "__main__":
    main()
