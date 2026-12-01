class BubbleSort:
    def __init__(self, arr):
        self.arr = arr
    
    # Compare and push it to last
    def sort(self):
        for i in range(len(self.arr)-1):
            print("Pass", i+1)
            for j in range(len(self.arr)-1-i):
                if self.arr[j] > self.arr[j+1]:
                    temp = self.arr[j+1]
                    self.arr[j+1] = self.arr[j]
                    self.arr[j] = temp
                print(self.arr)        
        return self.arr

class BubbleSort_Optimized:
    def __init__(self):
        pass

    def sort(self, arr):
        for i in range(len(arr)-1):
            swapped = False
            print("Pass", i+1)
            for j in range(len(arr)-1-i):
                if arr[j] > arr[j+1]:
                    arr[j], arr[j+1] = arr[j+1], arr[j]
                    swapped = True
                    print(arr)
            if not swapped:
                break
        return arr

if __name__ == "__main__":
    arr = [1,2,3,4,5]    
    print("Bubble Sort:")
    bubble_sort = BubbleSort(arr)
    bubble_sort.sort()
    print(arr)

    print("Bubble Sort Optimized: ")
    nums = [7,1,3,2,5,6]
    bubble_sort_opt = BubbleSort_Optimized()
    bubble_sort_opt.sort(nums)
    print(nums)
