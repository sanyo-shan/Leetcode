class SelectionSort:
    # Find the minimum element in the unsorted array and swap it with the first element of the unsorted array.
    #  Repeat this process for the remaining unsorted elements until the entire array is sorted.

    def sort(self, arr):
        for i in range(len(arr)-1):
            min_index = i
            for j in range(i, len(arr)-1):
                if arr[j] < arr[min_index]:
                    min_index = j
            arr[i], arr[min_index] = arr[min_index], arr[i]

        return arr
    
if __name__ == "__main__":
    arr = [2,1,3,4,5]
    selection_sort = SelectionSort()
    print(selection_sort.sort(arr))
