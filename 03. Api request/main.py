import requests

# it worked because those projects live directly under the (nanuchi "GitLab personal namespace")
response = requests.get("https://gitlab.com/api/v4/users/itotti10/projects")

# if projects are inside (GitLab "group1")
# response = requests.get("https://gitlab.com/api/v4/groups/group14822410/projects")
# we could use https://gitlab.com/api/v4/groups/group14822410/projects?visibility=public'
# [?visibility=public] for public projects

# print(response)
# print(response.status_code)
# print(response.json())
# print(type(response.json()))
# print(response.json()[0])

my_projects=response.json()

for project in my_projects:
    print(f"project name: {project['name']}\nproject url: {project['web_url']}\n")