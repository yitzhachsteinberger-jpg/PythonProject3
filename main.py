class Person:
    """
    Represents a real-world person in the NitzTok domain.
    Holds a name and a list of interests.
    """

    def __init__(self, name):
        """
        Initialize a Person.

        Args:
            name (str): The person's real name.
        """
        pass

    def get_interests(self):
        """
        Get the person's interests.

        Returns:
            list[str]: The interests list.
        """
        pass

    def get_name(self):
        """
        Get the person's real name.

        Returns:
            str: The person's name.
        """
        pass

    def add_interest(self, interest):
        """
        Add a new interest if it is not already in the list.

        Args:
            interest (str): The interest to add.
        """
        pass

    def remove_interest(self, interest):
        """
        Remove an existing interest if present.

        Args:
            interest (str): The interest to remove.
        """
        pass


class User(Person):
    """
    Represents a NitzTok user profile (inherits from Person).
    Encapsulates followers/following and interacts with posts.
    """

    def __init__(self, name, username):
        """
        Initialize a User.

        Args:
            name (str): Real name.
            username (str): Network handle.
        """
        pass

    # ----- Basic Getters / Setters -----
    def get_username(self):
        """
        Get the user's handle.

        Returns:
            str: The username.
        """
        pass

    def get_bio(self):
        """
        Get the user's bio.

        Returns:
            str: The bio text.
        """
        pass

    def set_bio(self, new_bio):
        """
        Update the user's bio.

        Args:
            new_bio (str): New bio text.
        """
        pass

    def get_followers(self):
        """
        Get followers as usernames.

        Returns:
            list[str]: Followers' usernames.
        """
        pass

    def get_following(self):
        """
        Get following as usernames.

        Returns:
            list[str]: Usernames this user follows.
        """
        pass



    # ----- Follow / Unfollow -----
    def follow(self, other_user):
        """
        Follow another user (updates both sides).

        Args:
            other_user (User): The user to follow.
        """
        pass

    def unfollow(self, other_user):
        """
        Unfollow another user (updates both sides).

        Args:
            other_user (User): The user to unfollow.
        """
        pass

    # ----- Post Interactions -----
    def comment_post(self, post, text):
        """
        Comment on a post.

        Args:
            post (Post): Target post.
            text (str): Comment content.
        """
        pass

    def like_post(self, post):
        """
        Like a post.

        Args:
            post (Post): Target post.
        """
        pass

    # ----- Profile Info -----
    def get_profile_info(self):
        """
        Print a readable profile summary.
        """
        pass

class Influencer(User):
    """
    A special User who can publish content to NitzTok.
    """

    def __init__(self, name, username):
        """
        Initialize an Influencer.

        Args:
            name (str): Real name.
            username (str): Network handle.
        """
        pass

    def create_post(self, text, network):
        """
        Create a new post and publish it to the network.

        Args:
            text (str): Post content.
            network (Network): Network instance to publish to.
        """
        pass


class Post:
    """
    Represents a post in NitzTok.
    Holds author, text, comments and likes.
    """

    def __init__(self, author, text):
        """
        Initialize a Post.

        Args:
            author (User): Post author (usually an Influencer).
            text (str): Post body.
        """
        self.author = author
        self.text = text
        self.comments_list = {}
        self.likes_list = []

    def add_comment(self, user, text):
        """
        Add (or overwrite) a comment by the given user.

        Args:
            user (User): Commenting user.
            text (str): Comment content.
        """
        self.comments_list[user.get_username()] = text
        print("The user has commented on the post")

    def add_like(self, user):
        """
        Add a like from the given user.

        Args:
            user (User): Liking user.
        """
        self.likes_list.append(user.get_username())
        print("The user has liked the post")

    def get_text(self):
        """
        Get the post's text.

        Returns:
            str: Post content.
        """
        return self.text

    def get_author(self):
        """
        Get the author's username.

        Returns:
            str: Author's handle.
        """
        return self.author.get_username()

    def get_likes_list(self):
        """
        Get the usernames who liked this post.

        Returns:
            list[str]: Likes list.
        """
        return self.likes_list

    def get_comments_list(self):
        """
        Get the comments mapping.

        Returns:
            dict[str, str]: username -> comment text.
        """
        return self.comments_list

    def get_details(self):
        """
        Print a detailed view of the post.
        """
        print("Post Details")
        print("-" * 30)
        print(f"Author: @{self.get_author()}")
        print(f"Post: {self.text}")
        print(f"Likes: {len(self.likes_list)}")

        if self.comments_list:
            print("\nComments:")
            for username, comment in self.comments_list.items():
                print(f"• @{username}: {comment}")
        else:
            print("\nNo comments yet.")
        print("-" * 30)


class Network:
    """
    Represents the NitzTok network that manages the global feed.
    """

    def __init__(self, name):
        """
        Initialize the network.

        Args:
            name (str): Network name.
        """
        self.name = name
        self.feed = []

    def add_post(self, post):
        """
        Add a post to the global feed.

        Args:
            post (Post): Post to add.
        """
        self.feed.append(post)
        print(f"The post has been added to the {self.name} network.")

    def show_feed(self):
        """
        Print the 10 most recent posts (newest first).
        """
        print("NitzTok Feed")
        print("=" * 30)

        if not self.feed:
            print("The feed is currently empty.")
            print("=" * 30)
            return

        recent_posts = self.feed[-10:][::-1]

        for i, post in enumerate(recent_posts, start=1):
            print(f"{i}. @{post.get_author()}: {post.get_text()}")
            print(f"{len(post.get_likes_list())} likes | {len(post.get_comments_list())} comments")
            print("-" * 30)

    def show_post(self, index):
        """
        Show a post by its index in the feed.

        Args:
            index (int): Zero-based index in the feed.
        """
        print("NitzTok Post Viewer")
        print("=" * 30)

        if not self.feed:
            print("The feed is currently empty.")
            print("=" * 30)
            return

        if index < 0 or index >= len(self.feed):
            print("There is no post at this index.")
            print("=" * 30)
            return

        post = self.feed[index]
        post.get_details()
