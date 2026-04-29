---
Title: The Full Workflow
Description: This is a walkthrough of everything I had to do to get my modules/Cardinals_fetch.py file set up. the first full script I was able to write. I followed it up with the 
---

# The Full Workflow
Setting Up the Environment
> Opened VS Code, created the Daily-Digest project folder inside ~/Niko/Coding Practice/Projects/

> Created a virtual environment (.venv) to keep project libraries isolated

> Created the file structure — main.py, modules/, and all the individual fetch files
> Added .gitignore immediately to protect secrets and junk files

Connecting to GitHub
> Initialized git locally with git init

> Configured your identity with git config --global user.name and git config --global user.email

> Created a private repo on GitHub and connected it with git remote add origin

> Made your first commit and push — the initial project structure landed on GitHub

Writing the First Module

Opened modules/Cardinals_fetch.py and wrote get_STL_Cardinals_update()
Learned what import, def, params, requests.get(), .json(), if/else, and return all do
Hit your first real errors — KeyError: totalGames, wrong param names (sportID vs sportId), wrong date format
Used print(data) to inspect the raw API response and debug from the actual data
Got it working — Seattle Mariners @ St. Louis Cardinals: 11-9 (Final)
Committed that working state

The Branch Workflow

Created a feature branch new_feature/dynamic-date with git checkout -b
Replaced the hardcoded date with date.today() - timedelta(days=1) from Python's built-in datetime module
Added a second API call to check today's scheduled game
Learned the difference between date and datetime, fixed the import mismatch Pylance caught
Tested it — both yesterday's result and today's upcoming game printed correctly
Made two commits on the feature branch, pushed the branch to GitHub
Opened your first Pull Request on GitHub — saw the diff (+58 -20), confirmed no conflicts
Merged via GitHub's UI, then git pull to sync the merge commit back to your local machine
Deleted the local feature branch

What You Now Understand

Python basics — variables, strings, integers, f-strings, dictionaries, lists, functions, imports, conditionals
APIs — what they are, how HTTP GET requests work, what JSON is, how to navigate nested data
Debugging — reading error messages, using print() to inspect live data
Git — init, add, commit, push, pull, branch, merge, pull request, conflict concept
VS Code — Explorer, Source Control panel, integrated terminal, Pylance error detection
Project structure — separation of concerns, modules, root vs subfolder navigation
Virtual environments — why they exist and how to activate them

You built a working live data fetcher, learned a complete professional git workflow, and did it all in one session. Now let's write the README and move to the news fetcher.





