#Work1
title = " Hello ".strip()
valid = 1 <= len(title) <= 50
if valid:
    print("lulus")
else:
    print("Gagal")
#work2
views = 25
if views == 0:
    label = "New"
elif views < 100:
    label = "Growing"
else:
    label = "Popular"
print(label)
#Work3
signed_in = True
user_id = "user-a"
author_id = "user-b"
can_edit = signed_in and user_id == author_id
print(can_edit)
print(not signed_in)
#work4
image_path = None
if image_path is None:
    print("No image")
title = ""
if not title:
    print("blank title")
print(image_path == title)