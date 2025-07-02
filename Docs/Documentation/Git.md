# Git commands and Workflows

## Repositories

In general I want to keep 2 different remote repositories for each project.
One repository will be on github and the other will bw in /NAS/Vcs.

The local working directory is in /Nas/Projects/MasterProject/TopLevel/.

```yaml
---
Omada:
    WorkingDir: /NAS/Projects/MasterProject/TopLevel/Python/Omada
    LocalRepository:
    RemoteRepositoryPinkPoppy: /NAS/Vcs/MasterProject/TopLevel/Python/Omada.git
    RemoteRepositoryGitHub: "https://github.com/DBrianKimmel/Omada"
```

```bash
# Go to working directory
cd /NAS/Projects/MasterProject/TopLevel/Python/Omada

# Create a bare repository for Omada
mkdir -p /NAS/Vcs/MasterProject/TopLevel/Python/
git init --bare /NAS/Vcs/MasterProject/TopLevel/Python/Omada.git

#
```

## Workflow

There are four fundamental elements in the Git Workflow.
Working Directory, Staging Area, Local Repository and Remote Repository.

![Diagram](./images/Git-4areas.png)

If you consider a file in your Working Directory, it can be in three possible states.

1. **It can be staged.** Which means the files with the updated changes are marked to be committed to the local repository but not yet committed.
2. **It can be modified.** Which means the files with the updated changes are not yet stored in the local repository.
3. **It can be committed.** Which means that the changes you made to your file are safely stored in the local repository.
4. *git add* is a command used to add a file that is in the working directory to the staging area.
5. *git commit* is a command used to add all files that are staged to the local repository.
6. *git push* is a command used to add all committed files in the local repository to the remote repository. So in the remote repository, all files and changes will be visible to anyone with access to the remote repository.
7. *git fetch* is a command used to get files from the remote repository to the local repository but not into the working directory.
8. *git merge* is a command used to get the files from the local repository into the working directory.
9. *git pull* is command used to get files from the remote repository directly into the working directory. It is equivalent to a *git fetch* and a *git merge*.

## About remote repositories

[Remote Repository](https://docs.github.com/en/get-started/git-basics/managing-remote-repositories)

A remote URL is Git's fancy way of saying "the place where your code is stored."
That URL could be your repository on GitHub, or another user's fork, or even on a completely different server.

You can only push to two types of URL addresses:

* An HTTPS URL like https://github.com/user/repo.git
* An SSH URL, like git@github.com:user/repo.git

Git associates a remote URL with a name, and your default remote is usually called origin.

```bash
# Create a local repo
cd <repo top directory>
git init

# Make the branch to be main
git branch -M main

# Add README.md
echo "# <projectname>" >> README.md

# Add .gitignore
touch .gitignore

# Check code into local repo
git commit -m 'Initial check in'

#
```

## SubModules

Git submodules allow you to include other Git repositories (subprojects) within a parent repository (root project).
Each subproject maintains its own Git repository, allowing for independent versioning while still being linked under the parent project.
This setup allows teams to work on different modules independently while managing all related modules from a single repository.

This has gotten too big for a single git repository

```bash
# List all the items in a repository.
git ls-tree --full-tree --name-only -r HEAD

# To add a submodule:
git submodule add https://github.com/<user>/<repo-name> <path-to-submodule>
# This command adds a specific repository as a submodule in the desired path and tracks it in the .gitmodules file in the root project.

# Initializing and Cloning Submodules
# After cloning the root repository, use:
git submodule update --init --recursive
# This fetches the code for all submodules and initializes them.
# The --recursive flag ensures that any nested submodules are also cloned.

# Updating Submodules
# You can pull changes for all submodules with:
git submodule foreach --recursive git pull origin master
# The foreach command iterates through each submodule, allowing you to execute commands across all of them.
# Here, it pulls updates from the master branch.

# Managing Submodule Changes
# To stage, commit, and push changes in each submodule, use:
git submodule foreach --recursive git add .
git submodule foreach --recursive git commit -m "Update submodule"
git submodule foreach --recursive git push origin master
# This sequence stages, commits, and pushes any changes in all submodules, ensuring they’re in sync with the root project.

# Switching Branches Across Submodules
# If you need all submodules on a specific branch:
git submodule foreach --recursive git checkout [branch-name]
#  This is helpful when aligning all submodules to a development branch or deploying changes across modules.

```
