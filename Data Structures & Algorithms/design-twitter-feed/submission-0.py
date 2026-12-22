import heapq

class Twitter:#single Twitter instance manages all users, their tweets, and their following relationships.

    def __init__(self):
        self.tweets = {}# userId -> [(time, tweetId), ...]. maybe use defualtdict next time
        self.following = {}#userId -> set of followed userIds
        self.time = 0#counting recency
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets.setdefault(userId, []).append((self.time, tweetId))
        self.time+=1

    def getNewsFeed(self, userId: int) -> List[int]:#across all users that user follows and themselves
        following = self.following.get(userId, set()) | {userId}#set union
        heap = []#min heap of will hold 10 largest
        for f in following:#user ids
            items = self.tweets.get(f, [])[-10:]
            for item in items:
                heapq.heappush(heap, item)
            while len(heap) > 10:
                heapq.heappop(heap)
        
        return [x[1] for x in sorted(heap, reverse=True)]#most to least recent means largest to smallest time

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following.setdefault(followerId, set()).add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following.get(followerId, set()).discard(followeeId)
