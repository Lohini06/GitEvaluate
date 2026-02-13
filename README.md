# GitEvaluate 🚀
Turn GitHub repositories into recruiter-ready proof of skill, activity, and impact

---

## 📝 Problem Statement
Many students and early-career developers struggle to communicate their true skills on GitHub. Incomplete READMEs, poorly structured repositories, unclear commit history, and inconsistent activity make it hard for recruiters to evaluate candidates — even if their technical ability is strong.  

GitEvaluate was created to provide **objective feedback** on GitHub profiles, highlighting strengths, red flags, and actionable recommendations.

---

## 💡 Solution
GitEvaluate analyzes public GitHub profiles to generate a **Portfolio Score** and classify the profile into one of four tiers:

- 🔴 Needs Serious Improvement  
- 🟡 Developing Developer  
- 🟢 Strong Candidate  
- 🔥 Elite GitHub Profile  

It evaluates:

- Repository count and structure  
- Documentation (README) coverage  
- Commit activity and consistency  

It provides recruiters-style insights and improvement suggestions, helping students understand exactly what to improve to stand out.

---

## ⚡ Features
- Accepts a GitHub profile URL as input  
- Fetches public data via GitHub API  
- Computes a structured Portfolio Score (out of 60)  
- Displays profile tier (Elite, Strong, Developing, Needs Improvement)  
- Highlights **red flags**, **strengths**, and **actionable suggestions**  
- Clean, user-friendly interface with sections, emojis, and aligned feedback  

---

## 📊 Example Output
- **Username:** `your-github-username`  
- **Public Repositories:** 5  
- **Repositories with README:** 3  
- **Documentation Score:** 12 / 20  
- **Repository Strength Score:** 16 / 20  
- **Commit Score:** 10 / 20  
- **Total Score:** 38 / 60  
- **Profile Tier:** 🟢 Strong Candidate  

**Recruiter Feedback**  
- Red Flags:  
  - Some repositories lack README files  
  - Low commit consistency in certain projects  

- Strengths:  
  - Healthy number of repositories  
  - Documentation coverage is recruiter-friendly  

- Recommendations:  
  - Pin 3–4 high-quality projects  
  - Add measurable outcomes (e.g., improved performance by 30%)  
  - Enhance README files with problem statements, tech stack, and usage instructions  

---

## 🎥 Demo
[Watch Live Demo](https://drive.google.com/file/d/1cxDNfOt2Puvv23fhev7RwItx7EMNiUbw/view?usp=drivesdk)  

> The video shows the full workflow: entering a GitHub URL, generating the score, tier, and recruiter-style feedback.

---

## 🛠 Tech Stack
- **Backend:** Python, Flask  
- **API:** GitHub REST API  
- **Frontend:** HTML, CSS (responsive, clean card layout)  
- **Logic:** Portfolio scoring, tier classification, actionable feedback  