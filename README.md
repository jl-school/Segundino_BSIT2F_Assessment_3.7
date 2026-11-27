# Assessment 3.7: Sorting Algorithms

Creates an array from a full name (letters only, no duplicates, no symbols), then sorts it with **Insertion Sort**.

## Run (PyCharm or terminal)
```
python main.py
```

## Sample output
```
Enter your full name: Juan Dela Cruz
Full name     : Juan Dela Cruz
Unsorted array: ['J', 'U', 'A', 'N', 'D', 'E', 'L', 'C', 'R', 'Z']
Sorted array  : ['A', 'C', 'D', 'E', 'J', 'L', 'N', 'R', 'U', 'Z']
```

See `ALGORITHM.md` for the step-by-step sorting algorithm.

## Push to a NEW GitHub repository
1. On github.com, click **New repository**, name it (e.g. `sorting-assessment-3-7`), leave it empty, and create it.
2. In the project folder:
```
git init
git add .
git commit -m "Assessment 3.7: Insertion Sort of full name"
git branch -M main
git remote add origin https://github.com/<your-username>/sorting-assessment-3-7.git
git push -u origin main
```
(In PyCharm: VCS > Create Git Repository, then Git > Commit, then Git > Push.)
