---
Title: Fundamentals to Be Aware Of
Description: Quick guides and reminders so that I can stay on track, organized, and not messing up different time lines. 
---

# No Divergent Timelines
***AT THE START OF SESSION***
> git pull  
---
> ...do your work... *
---
> git add .
---
> git commit -m "your message"
---
> git push origin main   
***End of session no timelines diverged*** :)
---
# Creating new branch: Travel to project (repository) folder FIRST and enter following command-line
> git checkout -b feature/your-branch-name
---
---
*The conventions:*
> git checkout -b (create new branch and switch to it in one command)

> new_feature/ (prefix for new features)

> fix/ (prefix if you're fixing a bug
all lowercase, hyphens not underscores, no spaces)

---
---
---
# Initializing a new git repo in an existing  local folder and connect it to a newly created GitHub Repository

> cd ~/Niko/Coding_Projects/target_folder
---
> git init
---
> git add .
---
> git commit -m "Initial commit"
---
> git remote add origin https://github.com/yourusername/your-new-repo.git
---
> git push -u origin main
---
> DONE.
---
---
---
# Folder Awareness is key so that I don't mess up my projects
A branch is always the entire repository — not a single file.
When you create a branch, git takes a snapshot of every file in the project at that moment and gives you a parallel copy of all of it. When you're on that branch and edit Cardinals_fetch.py, only that branch's version of the file changes. *main stays untouched.*
Think of it like this:
main branch:
├── main.py           (version A)
├── Cardinals_fetch.py (version A)
├── news_fetch.py     (version A - empty)
└── docs/

feature/cardinals-improvements branch (copy of everything):
├── main.py           (version A - unchanged)
├── Cardinals_fetch.py (version B - your edits)
├── news_fetch.py     (version A - unchanged)
└── docs/
You only edited Cardinals_fetch.py but the branch contains all the files. Git is smart enough to only track what actually changed — so when you merge, it only applies the Cardinals_fetch.py difference back to main. Everything else was identical so nothing happens to those files.
This is actually what that +58 -20, 3 files changed output meant after your last merge — git knew exactly which files changed and which didn't.
So yes — create the branch, make your Cardinals changes, and all the other files just sit there unchanged. Ready to create it?Sonnet 4.6Adaptive



