class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = []
        pair = [ (p,s) for p, s in zip(position, speed)]
        pair.sort(reverse=True)
        for p, s in pair:
            fleets.append((target - p)/s)
            if len(fleets) >= 2 and fleets[-1] <= fleets[-2]:
                fleets.pop()
            
                 
        return len(fleets)
        