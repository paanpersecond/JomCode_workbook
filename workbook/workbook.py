#example1
title = "Hello"
views = 12
published = True
image_path = None
print(type(title))
print(type(views))
print(type(published))
print(type(image_path))
#example2
size_bytes = 1_500_000
size_mb = size_bytes / 1_000_000
print(size_mb)
print(2 + 3 * 4)
print((2 + 3) * 4)
print(23 // 5, 23 % 5)
#example3
title = " My  story "
clean_title = title.strip()
print(clean_title)
print(clean_title[:5])
print("Go"[:5])
print(f"{clean_title}: {len(clean_title)} characters")
#example4
first = "12"
second = "8"
print(first + second)
total = int(first) + int(second)
print(total)
print(f"{total} post published")