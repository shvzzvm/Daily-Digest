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
Tell me when that's done and we'll move to the news RSS fetcher — which is where you write your first for loop and start to see how all these modules will eventually combine.Sonnet 4.6Adaptive