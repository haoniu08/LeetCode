"""
355. Design Twitter

Design a simplified version of Twitter where users can post tweets, follow/unfollow another user, 
and is able to see the 10 most recent tweets in the user's news feed.

Implement the Twitter class:
Twitter() Initializes your twitter object.
void postTweet(int userId, int tweetId) Composes a new tweet with ID tweetId by the user userId. 
Each call to this function will be made with a unique tweetId.
List<Integer> getNewsFeed(int userId) Retrieves the 10 most recent tweet IDs in the user's news feed. 
Each item in the news feed must be posted by users who the user followed or by the user themself. 
Tweets must be ordered from most recent to least recent.
void follow(int followerId, int followeeId) The user with ID followerId started following the user with ID followeeId.
void unfollow(int followerId, int followeeId) The user with ID followerId started unfollowing the user with ID followeeId.

Example 1:
Input
["Twitter", "postTweet", "getNewsFeed", "follow", "postTweet", "getNewsFeed", "unfollow", "getNewsFeed"]
[[], [1, 5], [1], [1, 2], [2, 6], [1], [1, 2], [1]]
Output
[null, null, [5], null, null, [6, 5], null, [5]]
Explanation
Twitter twitter = new Twitter();
twitter.postTweet(1, 5); // User 1 posts a new tweet (id = 5).
twitter.getNewsFeed(1);  // User 1's news feed should return a list with 1 tweet id -> [5]. return [5]
twitter.follow(1, 2);    // User 1 follows user 2.
twitter.postTweet(2, 6); // User 2 posts a new tweet (id = 6).
twitter.getNewsFeed(1);  // User 1's news feed should return a list with 2 tweet ids -> [6, 5]. 
Tweet id 6 should precede tweet id 5 because it is posted after tweet id 5.
twitter.unfollow(1, 2);  // User 1 unfollows user 2.
twitter.getNewsFeed(1);  // User 1's news feed should return a list with 1 tweet id -> [5], since user 1 is no longer following user 2.
 
Constraints:
1 <= userId, followerId, followeeId <= 500
0 <= tweetId <= 104
All the tweets have unique IDs.
At most 3 * 104 calls will be made to postTweet, getNewsFeed, follow, and unfollow.
A user cannot follow himself.
"""

class Twitter:
    """
    1. a storage for tweets 
        -> u_id : tweet
    2. a storage for followee-follower relationship 
        -> u_id: following, followers
    """
    def __init__(self):
        self.tweets = deque()    # append left?
        self.user_map = defaultdict(set)  # follower : [followee]
        # self.user_tweets = defaultdict(list)    # u_id : [tweets]

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets.appendleft((userId, tweetId))
        # self.user_tweets[userId].append(tweetId)

    def getNewsFeed(self, userId: int) -> list[int]:
        followee_ids = self.user_map[userId]
        res = []
        for u_id, t_id in self.tweets:
            # if userId == u_id or userId in followee_ids:
            if userId == u_id or u_id in followee_ids:
                res.append(t_id)
                if len(res) == 10:
                    break
        return res
        
    def follow(self, followerId: int, followeeId: int) -> None:
        self.user_map[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        # self.user_map[followerId].remove(followeeId)
        self.user_map[followerId].discard(followeeId)

        
        
from collections import defaultdict
import heapq
from heapq import heapify, heappop, heappush

class Twitter_optimized:
    def __init__(self):
        self.timestamp = 0
        self.user_tweets = defaultdict(list)
        self.user_map = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.timestamp += 1
        self.user_tweets[userId].append((self.timestamp, tweetId))

    def getNewsFeed(self, userId: int) -> list[int]:
        res = []
        max_heap = []
        relevant_users = self.user_map[userId] | {userId}
        for u_id in relevant_users:
            # tweets = self.user_tweets[u_id]
            tweets = self.user_tweets.get(u_id)
            if tweets:
                idx = len(tweets) - 1
                timestamp, tweet_id = tweets[idx]
                max_heap.append((-timestamp, tweet_id, u_id, idx))
        heapify(max_heap)

        while max_heap and len(res) < 10:
            _, t_id, u_id, idx = heappop(max_heap)
            res.append(t_id)
            if idx > 0:
                idx -= 1
                t, t_id, = self.user_tweets[u_id][idx]
                heappush(max_heap, (-t, t_id, u_id, idx))
        return res
        
    def follow(self, followerId: int, followeeId: int) -> None:
        self.user_map[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        # self.user_map[followerId].remove(followeeId)
        self.user_map[followerId].discard(followeeId)
