class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        sublist = []
        combinations = []
        self.sweep_nums(sublist, n, 1, k, combinations)
        return combinations
    
    def sweep_nums(self, sublist, n, start, k, combinations):
        if len(sublist) == k:
            combinations.append(sublist[:])
            return
        for i in range(start, n+1):
            sublist.append(i)
            self.sweep_nums(sublist, n, i+1, k, combinations)
            sublist.pop()
        
        