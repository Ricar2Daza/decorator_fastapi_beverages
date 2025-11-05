# Simple in-memory storage for created beverages
# Each beverage will be stored as a dict with id, base, decorators, description, cost

_DB = []
_ID_SEQ = 1

def reset_db():
    global _DB, _ID_SEQ
    _DB = []
    _ID_SEQ = 1

def list_beverages():
    return list(_DB)

def add_beverage(bev_dict):
    global _ID_SEQ
    bev = bev_dict.copy()
    bev['id'] = _ID_SEQ
    _ID_SEQ += 1
    _DB.append(bev)
    return bev

def get_beverage(bev_id):
    for b in _DB:
        if b['id'] == bev_id:
            return b
    return None
