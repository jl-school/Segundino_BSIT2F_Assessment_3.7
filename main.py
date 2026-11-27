"""
Assessment 3.7: Sorting Algorithms
Sorting method used: Insertion Sort

Rules:
  - Build an array from the letters of your full name.
  - Duplicate letters are discarded (case-insensitive, first occurrence kept).
  - Symbols (and digits/spaces) are excluded.
  - Show two arrays: unsorted and sorted.
"""


def build_unsorted_array(full_name):
    """Keep only letters, drop duplicates, preserve original order."""
    letters = []
    for ch in full_name:
        if not ch.isalpha():          # exclude symbols, digits, spaces
            continue
        ch = ch.upper()               # treat 'a' and 'A' as the same letter
        if ch not in letters:         # discard duplicates
            letters.append(ch)
    return letters


def insertion_sort(arr):
    """Sort a list in ascending (A to Z) order. Returns a NEW list."""
    result = arr[:]                   # copy so the unsorted array stays intact
    for i in range(1, len(result)):
        key = result[i]               # element to insert
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]  # shift larger element to the right
            j -= 1
        result[j + 1] = key           # place key in its correct position
    return result


def main():
    full_name = input("Enter your full name: ").strip()
    if not full_name:
        full_name = "Juan Dela Cruz"  # default example
        print(f"No input given. Using example: {full_name}")

    unsorted_array = build_unsorted_array(full_name)
    sorted_array = insertion_sort(unsorted_array)

    print("\nFull name     :", full_name)
    print("Unsorted array:", unsorted_array)
    print("Sorted array  :", sorted_array)


if __name__ == "__main__":
    main()
