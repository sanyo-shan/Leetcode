# Find the target from the sum of the pairs.  
class TargetSum:
    def sum_of_pairs(self, arr, target):
        i = 0
        j = len(arr)-1
        while(True):
            if arr[i]+arr[j] > target:
                j-=1
            elif arr[i]+arr[j] < target:
                i+=1
            elif arr[i]+arr[j] == target:
                break
        
        return [i, j]


if __name__ == "__main__":
    arr = [1, 3, 4, 5, 7, 9]
    target = 9
    target_sum = TargetSum()
    print(target_sum.sum_of_pairs(arr, target))
