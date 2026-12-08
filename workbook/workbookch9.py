# #  #work1
# def parse_count(text):
#     try:
#         return int(text)
#     except ValueError:
#         return None

# print(parse_count("12"))
# print(parse_count("twelve"))
# #  #Work2
# def clean_title(text):
#     title = text.strip()
#     if not title:
#         raise ValueError("Title is required")
#     return title

# try:
#     clean_title("  ")
# except ValueError as error:
#     print(error)
# #  #work3
# def allowed_size(size):
#     return 0 < size <= (5 * 1024 * 1024)
#     assert allowed_size(0)
#     assert not allowed_size(5 * 1024 * 1024 + 1)
#     print("3checks passed")
# #   #work4
raw = "  Hello  "
cleaned = raw.strip()
print(repr(raw), len(raw))
print(repr(cleaned), len(cleaned))
assert len(cleaned) == 5      