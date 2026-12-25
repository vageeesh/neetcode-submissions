class Twitter:
    import heapq
    from collections import defaultdict

    def __init__(self):
        # trace what user fallow
        self.mapping = defaultdict(set)

        # track individual's post
        self.user_t = defaultdict(list)

        self.tweet_timer = {}

        self.global_timer = 999
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.global_timer += 1
        self.tweet_timer[tweetId] = self.global_timer

        if userId not in self.user_t:
            self.user_t[userId] = [tweetId]
        else:
            self.user_t[userId].append(tweetId)

    def getNewsFeed(self, userId: int) -> List[int]:
        p_array = []

        mapped_ids = self.mapping[userId]
        # add users self tweet as well
        mapped_ids.add(userId)
        tmp_array = []
        for each in mapped_ids:
            tmp_array += self.user_t[each]

        # fetch time for each tweet and heapify
        tmp_array_time = [[-self.tweet_timer[each], each]  for each in tmp_array]

        heapq.heapify(tmp_array_time)
        # get top 10
        c = 10
        while tmp_array_time and c:
            p_array.append((heapq.heappop(tmp_array_time)[1]))
            c -= 1

        return p_array
        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.mapping[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.mapping[followerId]:
            self.mapping[followerId].remove(followeeId)
        
