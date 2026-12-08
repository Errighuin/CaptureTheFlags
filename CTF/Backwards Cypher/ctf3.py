data = [105, 111, 100, 106, 123, 101, 117, 100, 121, 114, 95, 102, 114, 113, 95, 115, 98, 119, 107, 114, 113, 125]

def transform(values, k):
    out = ""

    for v in values:
        if 97 <= v <= 122:
            out += chr((v - 97 + k) % 26 + 97)
        else:
            out += chr(v)

    return out

print(transform(data, 3))   
