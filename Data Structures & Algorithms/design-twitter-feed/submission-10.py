# optimal solution is to use index and construct heap for only 10 + number of users.
class Twitter:
    from collections import defaultdict
    import heapq

    def __init__(self):
        self.t = 0
        # one user can fallow multiple users, so keep this in mind and use set
        self.umap = defaultdict(set)
        # user-id as key and list of time, tweet_id
        self.tweet = defaultdict(list)
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        # most recent should come first, so in min heap lets keep time in negetive for most recent
        self.t -= 1
        self.tweet[userId].append([self.t, tweetId])
        

    def getNewsFeed(self, userId: int) -> List[int]:
        # here, i have to first identify, who all fallowing & add user also
        # because i need user + fallowers tweets

        mapped_users = self.umap[userId]
        mapped_users.add(userId)

        # now i have all users and i have to pick top 10 only,
        # so i dont have to pick all the tweets of user and create heap,
        # just pick top 10 max only
        h = []

        res = []
        counter = 10

        for each_u in mapped_users:
            indx = len(self.tweet[each_u]) - 1

            if indx >= 0:
                time, tweet = self.tweet[each_u][indx]
                # i need index, user so for this user i can pick next index
                h.append([time, tweet, indx, each_u])

        # heapify
        heapq.heapify(h)

        # now i have all users recent tweet in order, so pick max 10
        while h and counter > 0:
            time, tweet, indx, each_u = heapq.heappop(h)
            
            # fetch next recent tweet & send to heap to findout next max
            indx -= 1
            if indx >= 0:
                next_time, next_tweet = self.tweet[each_u][indx]
                heapq.heappush(h, [next_time, next_tweet, indx, each_u])

            res.append(tweet)
            counter -= 1

        return res


    def follow(self, followerId: int, followeeId: int) -> None:
        self.umap[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.umap[followerId]:
            self.umap[followerId].remove(followeeId)
