#WorkEx1
titles = ["Hello", "Launch"]
for number, title in enumerate(titles, start=1):
    print(f"{number}. {title}") 
#workEx2
posts = [{"title": "Hello", "views": 2},
        {"title": "Launch", "views": 12}]
popular = [p["title"].upper() for p in posts
           if p["views"] > 10]
print(popular)
#WorkEx3
attempt = 0
while attempt < 3:
    attempt += 1
    print(f"Attempt {attempt}")
#workEx4
views = [3, 0, 7]
total = 0
for value in views:
    total += value
print(total)
for value in views:
    if value == 0:
        print("unviewed post found")
        break