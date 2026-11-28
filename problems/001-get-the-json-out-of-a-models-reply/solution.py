import json


def parse_model_json(reply):
    """Return the JSON object in a model's reply, or None if there isn't one."""
    n = len(reply)
    for i in range(n):
        l = n - i
        for j in range(i+1):
            # print(l, "|" + reply[j:l+j] + "|")
            if reply[j] != '{' or reply[l+j-1] != '}':
                continue
            try:
                res = json.loads(reply[j:l+j])
                return res
            except:
                continue
