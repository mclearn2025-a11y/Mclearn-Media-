# The 5412 has six content categories; school law runs through them, so the law items written as
# "Law, policy and governance" are folded into the official category each one tests.
RETAG = True
ORG = ('board member', 'board policy', 'collective bargaining', 'every student succeeds', 'pickering', 'garcetti', 'kennedy v.')
def tag(item):
    if item['category'] != 'Law, policy and governance':
        return None
    q = item['q'].lower()
    return 'Organizational leadership' if any(k in q for k in ORG) else 'Ethical leadership'
