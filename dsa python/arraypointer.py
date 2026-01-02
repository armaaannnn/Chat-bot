def calculateprofit(prices):
    
    l,r=0,1
    
    maxP=0
    
    while r != len(prices):
        
        if prices[r]<prices[l]:
            prof=prices[r]-prices[l]
            maxP=max(maxP,prof)
        else:
            l=r
        r+=1
    return maxP 