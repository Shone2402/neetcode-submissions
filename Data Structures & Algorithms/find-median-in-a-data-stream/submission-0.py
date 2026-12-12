class MedianFinder:

    def __init__(self):
        self.mx_hp=[]
        self.mn_hp=[]
        
        

    def addNum(self, num: int) -> None:


        if len(self.mx_hp)<=len(self.mn_hp):
            tp = heapq.heappushpop(self.mn_hp,num)
            heapq.heappush(self.mx_hp,-tp)
        else:
            tp = heapq.heappushpop(self.mx_hp,-num)
            heapq.heappush(self.mn_hp,-tp)
        


    def findMedian(self) -> float:

       
        if len(self.mx_hp)==len(self.mn_hp):
            return (-self.mx_hp[0]+self.mn_hp[0])/2
        else:
            return -self.mx_hp[0]
        