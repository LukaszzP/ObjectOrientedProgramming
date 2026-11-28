class SocialMediaProfile:
    def __init__(self, username):
        self.username = username
        self.posts = []

    def add_post(self, content):
        self.posts.append(content)

    def display_timeline(self):
        print(f"User: {self.username}")
        print("Timeline:")
        for index, post in enumerate(self.posts, start=1):
            print(f"{index}. {post}")


def main():
    user = SocialMediaProfile("johndoe")
    user.add_post("Hello, world!")
    user.add_post("Had a great day at the park!")
    user.add_post("What's up, Natalie? How are you?")
    user.display_timeline()


if __name__ == "__main__":
    main()
