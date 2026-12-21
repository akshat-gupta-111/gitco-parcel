# Parcel Post

A Python project for [Gitco](https://gitco.akshatcodes.me). This repo is for practice. GitHub issues, comments and pull requests here are public.

## Issue #1

Orders cost $5 to ship. The checkout still charges $5 on a $50 order. Give orders of $50 or more free delivery.

1. Fork this project and clone your fork. Open the folder. Use Python 3.11 or newer and Git. The starter branch comes from the original repo.
2. Set up a virtual environment. On Windows, use `.venv\Scripts\Activate.ps1` in PowerShell instead of the source line.

```sh
git remote add upstream https://github.com/akshat-gupta-111/gitco-parcel.git
git fetch upstream
git switch -c fix-parcel upstream/starter
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest
```

3. The first test should fail. Edit `parcel.py`. Run the tests again, then save the fix.

```sh
git add parcel.py
git commit -m "Fix issue one"
git merge upstream/main
```

4. Git should stop with a conflict. Lina changed the same line. Their update says “I added a $3 fee for remote deliveries. Keep that fee even when the base delivery is free.” Remove the conflict markers and keep both changes. If you need to start this merge again, use `git merge --abort` before redoing it. Avoid rebasing or squashing for this exercise.

```sh
python -m unittest
git add parcel.py
git commit -m "Combine both changes"
git push -u origin fix-parcel
```

5. Open a pull request against the original main branch. Use a clear title and include `Refs #1` and `python -m unittest` in your description. Copy your public review comment from Projects in Gitco. Post it as a separate PR comment. Never post your sign-in key.
6. Read the review. Update test_project.py, run the tests, commit, push and post the same command again. The bot compares Python structure without running your code. It closes accepted PRs without merging. The starter branch stays available for everyone.

Try the app locally with `python parcel.py 5000 --remote`.

<details><summary>Stuck? See the exact form for this exercise.</summary>

Before merging, change `return 500` to `return 0 if subtotal >= 5000 else 500`.

After merging, use `return (0 if subtotal >= 5000 else 500) + (300 if remote else 0)`. Other valid solutions may fall outside this practice checker.
</details>
