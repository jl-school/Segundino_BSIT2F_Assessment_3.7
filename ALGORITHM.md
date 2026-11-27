# Algorithm for the Sorting Process (Insertion Sort)

## Part A: Build the unsorted array
1. START
2. Read the full name.
3. Create an empty array `letters`.
4. For each character `ch` in the full name:
   1. If `ch` is not a letter (symbol, digit, or space), skip it.
   2. Convert `ch` to uppercase.
   3. If `ch` is already in `letters`, skip it (discard duplicate).
   4. Otherwise, append `ch` to `letters`.
5. `letters` is now the **unsorted array**.

## Part B: Sort using Insertion Sort
1. Copy the unsorted array into `sorted_array`.
2. For `i` from 1 to length - 1:
   1. Set `key = sorted_array[i]`.
   2. Set `j = i - 1`.
   3. While `j >= 0` and `sorted_array[j] > key`:
      - Move `sorted_array[j]` one position to the right (`sorted_array[j+1] = sorted_array[j]`).
      - Decrease `j` by 1.
   4. Place `key` at `sorted_array[j + 1]`.
3. `sorted_array` is now sorted A to Z.
4. Display the unsorted array and the sorted array.
5. END

## Flowchart (text form)
```
START -> Input full name -> Filter letters / remove symbols
      -> Remove duplicates -> UNSORTED ARRAY
      -> i = 1
      -> [i < n?] --no--> Display both arrays -> END
           |yes
      -> key = arr[i]; j = i-1
      -> [j >= 0 and arr[j] > key?] --yes--> arr[j+1] = arr[j]; j = j-1 (repeat)
           |no
      -> arr[j+1] = key; i = i+1 -> back to [i < n?]
```

## Example: "Juan Dela Cruz"
- Letters kept, duplicates removed (first occurrence): `J U A N D E L C R Z`
- Unsorted: `['J','U','A','N','D','E','L','C','R','Z']`
- Sorted:   `['A','C','D','E','J','L','N','R','U','Z']`

## Complexity
- Time: O(n^2) worst/average, O(n) best (already sorted)
- Space: O(1) extra (sorting in place on the copy)
