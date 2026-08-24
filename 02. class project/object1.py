from user import User
from post import Post

app_user_one=User("nn@nn.com", "totti", "pwd1", "DevOps Engineer")
app_user_one.get_user_info()

app_user_two=User("nana@nn.com", "nana", "pwd2", "Agent")
app_user_two.get_user_info()

new_post=Post("on a secret mission today", app_user_two.name)
new_post.get_user_info()