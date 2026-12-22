class Twitter:

    def __init__(self):
        #count, tweetMap để store [count, tweetId], followMap để store user follow ai
        self.count = 0
        self.tweetMap = defaultdict(list)
        self.followMap = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        #add tweet vào tweetMap của userId
        self.tweetMap[userId].append([self.count, tweetId])
        self.count -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        #tạo minHeap
        #đi qua từng thg follower của userId này 1, add bài tweet mới nhất của follower đó, r heapify cái heap
        #while loop để add answer vào res list, sau khi add vào res, add bài mới nhì của follower đó
        res, minHeap = [], []

        self.followMap[userId].add(userId)
        for followeeId in self.followMap[userId]:
            if followeeId in self.tweetMap:
                idx = len(self.tweetMap[followeeId])-1
                cnt, tweetId = self.tweetMap[followeeId][idx]
                heapq.heappush(minHeap,[cnt, tweetId, followeeId, idx-1])
        
        while minHeap and len(res) < 10:
            cnt, tweetId, followeeId, idx = heapq.heappop(minHeap)
            res.append(tweetId)

            if idx >= 0:
                print(idx)
                nxtCnt, nxtTweetId = self.tweetMap[followeeId][idx]
                heapq.heappush(minHeap,[nxtCnt, nxtTweetId, followeeId, idx-1])
        return res


    def follow(self, followerId: int, followeeId: int) -> None:
        #add followeeId vào set của followerId
        self.followMap[followerId].add(followeeId)
    
    def unfollow(self, followerId: int, followeeId: int) -> None:
        #remove followeeId vào set của followerId
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)