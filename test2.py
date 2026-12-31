def add_item(item, items=[]):
    items.append(item)
    return items

def get_user(db, name):
    return db.execute("SELECT * FROM users WHERE name = '" + name + "'")

def last(nums):
    return nums[len(nums)]