---
Title: The Full Workflow
Description: This is a walkthrough of everything I had to do to get my modules/Cardinals_fetch.py file set up. the first full script I was able to write. I followed it up with the 
---

# The Full Workflow
Setting Up the Environment

Opened VS Code, created the Daily-Digest project folder inside ~/Niko/Coding Practice/Projects/
Created a virtual environment (.venv) to keep project libraries isolated
Created the file structure — main.py, modules/, and all the individual fetch files
Added .gitignore immediately to protect secrets and junk files

Connecting to GitHub

Initialized git locally with git init
Configured your identity with git config --global user.name and git config --global user.email
Created a private repo on GitHub and connected it with git remote add origin
Made your first commit and push — the initial project structure landed on GitHub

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

---

The Notification — Click "Never"
VS Code detected that your parent folders (Projects, Niko, etc.) also contain git-trackable folders and is asking if you want to open those repos too. You don't. Click Never — you only ever want VS Code tracking Daily-Digest. This notification would keep popping up otherwise.

Saving the Workflow Doc
Great idea. Create a docs folder in your project for reference material like this. In the terminal:
bashmkdir docs
Then create a new file in VS Code — right click the docs folder in the sidebar, click New File, name it workflow-notes.md.
Paste the full workflow summary in there and save it. It lives in your project, it's readable in VS Code with markdown preview (press Cmd+Shift+V), and it'll be on GitHub too.
This is actually a legitimate practice — developers keep docs/ folders in projects all the time for exactly this reason. You could also eventually add things like:

How to run the script manually
What each module does
API sources and where to get keys
Your cron schedule when you set that up

That same folder will be useful when you come back to this project after a week away and forget how everything connects. Commit it once you've saved it — "Add workflow notes to docs folder".

Now — what change were you wanting to make to your Drafts action script? That's JavaScript by the way, not Python. A completely different language but same logic concepts apply.You said: really quickly, i want to keep this drafts script open before i forget my idea.really quickly, i want to keep this drafts script open before i forget my idea. how do i unlink it from this workspace since its still in the dail-ydigest workspace?5:24 PMClaude responded: It's not actually linked to your workspace — it's just open as a floating file tab.Identified user's need to detach drafts script from workspaceIdentified user's need to detach drafts script from workspaceIt's not actually linked to your workspace — it's just open as a floating file tab. VS Code lets you open any file from anywhere on your computer without it being part of your project.
To separate it cleanly, right click the tab that says Drafts Script_create new daily note.js at the top and select "Move into New Window". That pops it out into its own VS Code window completely separate from Daily-Digest.
Then you can work on both side by side — Daily-Digest workspace on one side, Drafts script in its own window on the other.
What change were you thinking of making to it?You said: no but its still under the Daily-Drafts (workspace)no but its still under the Daily-Drafts (workspace)5:25 PMClaude responded: Look at the file path at the top of that file — it says:Reconciled file location discrepancy with workspace configurationReconciled file location discrepancy with workspace configurationLook at the file path at the top of that file — it says:
Users > Knowledge > Niko > Coding Practice > Projects > Drafts_Practice > Drafts Script...
It's not inside Daily-Digest at all. It lives in a completely separate Drafts_Practice folder. It's just open as a tab — VS Code lets you open any file from anywhere on your Mac as a tab without it being part of the workspace.
Notice the Explorer sidebar on the left only shows Daily-Digest files — the Drafts script isn't listed there. It won't be committed or tracked by your Daily-Digest git repo.
So you're safe — just leave it open as a tab and tell me what change you want to make to it.You said: no i opened up the drafts script while in the daily digest virtual environment.no i opened up the drafts script while in the daily digest virtual environment. the tab was originally like this screenshot attached. how. I opened this script up while i was working within the daily-digest workspace in vs code. i know its not in that folder via file path5:27 PMClaude responded: You're right that it looks like it's inside the workspace because you opened it while Daily-Digest was active.Clarified that opening files doesn't associate them with workspaceClarified that opening files doesn't associate them with workspaceYou're right that it looks like it's inside the workspace because you opened it while Daily-Digest was active. But it's purely cosmetic — it's just a tab.
The proof is right there in the breadcrumb at the top:
Users > Knowledge > Niko > Coding Practice > Projects > Drafts_Practice
And it's not listed in the Explorer sidebar — only your Daily-Digest files are there. Git has no idea that file even exists.
The workspace is defined by the folder, not by what tabs you have open. You could open a file from your Desktop as a tab and git still wouldn't touch it.
So don't worry about it at all — it's completely isolated. Just treat it as a separate file you have open for reference.
Now what was the change you wanted to make to it?You said: yea but if i make changes to it while im in this virtual environment isnt that an issue?yea but if i make changes to it while im in this virtual environment isnt that an issue?5:28 PMClaude responded: No — the virtual environment has nothing to do with this either.No — the virtual environment has nothing to do with this either.
The .venv only affects Python. It controls which Python libraries are available when you run Python scripts. It has zero effect on JavaScript files, and it has zero effect on files outside the Daily-Digest folder.
Think of it this way:

Workspace = which files VS Code shows in the Explorer sidebar
Virtual environment = which Python libraries are loaded when you run Python
Git = which files in the Daily-Digest folder are tracked and committed

That Drafts script is JavaScript, lives in a different folder, and git doesn't know it exists. None of those three things can touch it.
The only way editing that file would be an issue is if it lived inside your Daily-Digest folder — then git would see it as an untracked file. But it's in Drafts_Practice, a completely separate folder.
You're safe. Edit it freely. What's the change you wanted to make?You said: Saving the Workflow DocSaving the Workflow Doc
Great idea. Create a docs folder in your project for reference material like this. In the terminal:
bashmkdir docsThen create a new file in VS Code — right click the docs folder in the sidebar, click New File, name it workflow-notes.md.
Paste the full workflow summary in there and save it. It lives in your project, it's readable in VS Code with markdown preview (press Cmd+Shift+V), and it'll be on GitHub too.
This is actually a legitimate practice — developers keep docs/ folders in projects all the time for exactly this reason. You could also eventually add things like:How to run the script manuallyWhat each module doesAPI sources and where to get keysYour cron schedule when you set that up
That same folder will be useful when you come back to this project after a week away and forget how everything connects. Commit it once you've saved it — "Add workflow notes to docs folder".this is where i left off. i now have a folder named docs within my daily-digest folder. i want to do all of the navigating and file/folder creating/moving in terminal because i want to get more and more familiar. im already familiar with moving files around on the computer via copy paste right click new folder etc. i want an in-depth understanding of my 14 in macbook pro with the apple M2 pro chip and its file sytem and its shell and what all of that even means (and eventually the same to my alienware m17 r3). i want this project to be as informative as possible, i want to make the content aggregator but i am more interested in gaining fundamental understanding so that later on i can apply this to bigger and bigger projects. REMEMBER THIS.Show more5:38 PM2 / 2Claude responded: Noted and remembered.Recognized user's priority: terminal mastery over project completionRecognized user's priority: terminal mastery over project completionThe user wants to understand their Mac's file system, shell, and terminal at a fundamental level. They want to do everything in the terminal. Let me give them a thorough explanation and then get them back on track with creating the workflow notes file.DoneNoted and remembered. That's the right mindset — the tool is just the excuse, the understanding is the actual goal. Let me give you that foundation now.

Your MacBook Pro M2 — What's Actually Inside
Your Mac is fundamentally a piece of hardware running software in layers. Understanding those layers is understanding your computer.
The Hardware Layer
Your M2 Pro chip is Apple Silicon — ARM architecture. This is different from Intel chips (x86 architecture) which most Windows machines use, including your Alienware. The architecture determines the actual machine code the CPU understands. This is why you can't just take a Windows .exe program and run it on a Mac — the CPU literally speaks a different instruction set. Python, however, is interpreted — the Python runtime handles translation, which is why Python code runs on both.
Your M2 Pro has a unified memory architecture — the CPU, GPU, and RAM all share the same memory pool. This is why M-series Macs are so fast — data doesn't have to travel between separate chips.
The Kernel — Darwin/XNU
The deepest layer of software is the kernel — the core of the operating system that talks directly to hardware. macOS's kernel is called XNU (X is Not Unix) and the overall OS foundation is called Darwin. It's open source and based on BSD Unix, which is why macOS and Linux feel so similar in the terminal — they share ancient common ancestors.
The kernel manages everything — memory, CPU scheduling, file system access, hardware drivers. You never interact with it directly, but everything you do eventually passes through it.
The File System — APFS
Your Mac uses APFS (Apple File System), introduced in 2017. Your Alienware almost certainly uses NTFS (Windows) or possibly ext4 (if running Linux). The file system is the system that organizes how data is physically stored on your SSD and how the OS keeps track of where everything is.
Everything in APFS is organized as a tree starting from / — the root. Every single file on your Mac lives somewhere under /. Here's the top level:
/
├── Applications/     ← your apps (.app bundles)
├── Library/          ← system-wide settings and frameworks
├── System/           ← macOS itself, don't touch
├── Users/            ← all user home folders
│   └── mdaikozeta/   ← your home folder, aliased as ~
│       ├── Desktop/
│       ├── Documents/
│       ├── Downloads/
│       └── Niko/     ← where your projects live
├── etc/              ← system configuration files
├── tmp/              ← temporary files, cleared on reboot
├── usr/              ← Unix system tools and libraries
│   ├── bin/          ← standard Unix commands (ls, cd, etc)
│   └── local/        ← where Homebrew installs things
└── var/              ← logs, databases, variable data
When you type cd ~ you're going to /Users/mdaikozeta. The ~ is just a shorthand the shell provides.
Hidden Files
Files and folders starting with . are hidden from Finder by default but visible in terminal. That's why .venv, .env, .gitignore don't show in Finder unless you press Cmd+Shift+.. The convention comes from Unix — dotfiles are configuration files that should stay out of the way.

The Shell — What It Actually Is
The shell is a program that runs inside Terminal and interprets text commands. It's the interface between you and the kernel. When you type ls, the shell:

Reads your input
Finds the ls program (stored at /bin/ls)
Asks the kernel to execute it
Displays the output back to you

Your Mac runs Zsh (Z Shell) by default since macOS Catalina (2019). Before that it was Bash. They're both shells — programs that interpret commands — with slightly different features and syntax. Zsh has better autocomplete and theming. Your Alienware running Linux likely uses Bash by default.
When you open Terminal, Zsh loads a configuration file called .zshrc from your home folder. This file runs automatically every time you open a new terminal window. It's where you can set up shortcuts, customize your prompt, add folders to your PATH, etc. You don't have one yet but you will eventually.
PATH is one of the most important concepts in the shell. It's a list of folders the shell searches when you type a command. When you type python3, the shell doesn't magically know where Python is — it looks through every folder in PATH until it finds a program called python3. You can see your PATH right now:
bashecho $PATH
It'll print something like:
/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
Each folder separated by :. When Homebrew installs something, it puts it in /usr/local/bin or /opt/homebrew/bin (for Apple Silicon), which is why after installing a tool with brew you can just type its name — brew added it to a place PATH already knows about.

Terminal Commands You Should Know Cold
You know some of these already. Here's the full foundation:
Navigation:
bashpwd          # print working directory — where am I right now?
ls           # list files in current folder
ls -la       # list ALL files including hidden, with details
ls -L 2      # list 2 levels deep (you've used this)
cd ~         # go home
cd ..        # go up one folder
cd -         # go back to previous folder (like browser back button)
Creating things:
bashmkdir docs              # make a directory
mkdir -p docs/guides    # make nested directories in one command
touch file.md           # create an empty file
Moving and copying:
bashmv oldname.md newname.md          # rename a file
mv file.md docs/                  # move file into docs folder
cp file.md docs/file-copy.md      # copy a file
cp -r modules/ modules-backup/    # copy entire folder (-r means recursive)
Deleting — be careful, no trash:
bashrm file.md          # delete a file permanently
rm -r foldername/   # delete entire folder permanently
Reading files:
bashcat file.md         # print entire file contents to terminal
head file.md        # print first 10 lines
tail file.md        # print last 10 lines
less file.md        # scroll through file (q to quit)
Finding things:
bashfind . -name "*.py"         # find all python files from current folder down
grep "import" main.py       # find lines containing "import" in a file
grep -r "requests" modules/ # search recursively through a folder
System info:
bashuname -a        # kernel and system info
sw_vers         # macOS version
top             # live CPU and memory usage (q to quit)
df -h           # disk space usage
which python3   # shows exactly where a program lives on disk

Now — Create the Workflow Notes File in Terminal
You have the docs folder. Now create the file:
bashcd ~/Niko/Coding\ Practice/Projects/Daily-Digest
touch docs/workflow-notes.md
Note the backslash before the space in Coding\ Practice — spaces in folder names need to be escaped in terminal, or you wrap the whole path in quotes:
bashcd "~/Niko/Coding Practice/Projects/Daily-Digest"
The backslash tells the shell "this space is part of the name, not a separator between two arguments." This is one of the reasons developers conventionally avoid spaces in project and file names — it's just cleaner in terminal. Your Daily-Digest folder uses a hyphen for exactly this reason.
Once the file is created, open it in VS Code by clicking it in the sidebar, paste in the full workflow summary, and save. Then:
bashgit add .
git commit -m "Add docs folder with workflow notes"
git push
Tell me when that's done and we'll move to the news RSS fetcher — which is where you write your first for loop and start to see how all these modules will eventually combine.