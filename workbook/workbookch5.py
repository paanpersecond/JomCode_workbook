#work1
titles = ["Hello", "Learning"]
titles.append("Launch")
print(titles[0])
print(titles[-1])
print(len(titles))
#Work2
post = {"id": "p1", "title": "Hello"}
post["title"] = "Updated"
print(post["title"])
print(post.get("image_path"))
print("title" in post)
#work3
dimensions = (1920, 1080)
width, height = dimensions
authors = {"Ada", "Lin" , "Ada"}
print(width, height)
print(sorted(authors))
#work4
post = {"title": "Original"}
alias = post
copy = post.copy()
alias["title"] = "Changed"
print(post["title"])
print(copy["title"])