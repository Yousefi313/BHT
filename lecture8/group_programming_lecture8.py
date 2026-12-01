#  Different ways of writing the following code:

#  Method 1
# def check_user_access(user):
#     if user.role == 'admin':
#         if user.active:
#             if user.has_permission('access_panel'):
#                 for i in range(len(user.accessible_panels)):
#                     print(user.accessible_panels[i])
#                 return True
#     return False

#  Method 2
# def check_user_access(user):
#     if user.role == 'admin' and user.active and user.has_permission('access_panel'):
#         [print(ap) for ap in user.accessible_panels]  # we want the side effect, not the list
#         return True
#     return False

#  Method 3 (Using any() function)
#  Beyond the lecture (Lecture 8)
#
# ⚠️ Where the lecture differs from common style: using a list comprehension only for its side effect
# ([print(ap) for ap in ...]) is generally considered bad practice in the Python community.
# It builds a list of Nones that gets thrown away right away, and reviewers
# read comprehensions as "this creates a list." The standard version is a plain loop:
def check_user_access(user):
    conditions = [
        user.role == "admin",
        user.active,
        user.has_permission("access_panel"),
    ]
    if all(conditions):
        for ap in user.accessible_panels:
            print(ap)
        return True
    return False

#  Another common style: guard clauses (early return). Instead of nesting,
#  you exit early when a condition fails:
# def check_user_access(user):
#     if user.role != 'admin':
#         return False
#     if not user.active:
#         return False
#     if not user.has_permission('access_panel'):
#         return False
#
#     for ap in user.accessible_panels:
#         print(ap)
#     return True