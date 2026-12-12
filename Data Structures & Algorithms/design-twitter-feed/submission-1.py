class Twitter:
    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)      # userId -> [(time, tweetId)], oldest first
        self.following = defaultdict(set)    # followerId -> {followeeId}

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time += 1                       # global clock orders tweets across users

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        for u in self.following[userId] | {userId}:   # include the user's own tweets
            if self.tweets[u]:
                i = len(self.tweets[u]) - 1           # newest tweet of u
                t, tid = self.tweets[u][i]
                heap.append((-t, tid, u, i))          # negate time for a max-heap
        heapq.heapify(heap)
        feed = []
        while heap and len(feed) < 10:
            _, tid, u, i = heapq.heappop(heap)
            feed.append(tid)
            if i > 0:                                 # push u's next older tweet
                t, nid = self.tweets[u][i - 1]
                heapq.heappush(heap, (-t, nid, u, i - 1))
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)   # discard: no error if absent

        
