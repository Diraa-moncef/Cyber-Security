with open("encrypted.bin", "rb") as f:
    ct = f.read()

key = bytes.fromhex("216b4f19")
pt = bytes(b ^ key[i % len(key)] for i, b in enumerate(ct))
print(pt)
