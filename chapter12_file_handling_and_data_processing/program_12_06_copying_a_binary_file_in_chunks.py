import os

with open("photo.bin", "wb") as f:              # stand-in for an image
    f.write(bytes(range(256)) * 400)            # 102,400 bytes

CHUNK = 16 * 1024
copied = 0
with (open("photo.bin", "rb") as src,
      open("photo_copy.bin", "wb") as dst):
    while chunk := src.read(CHUNK):             # b"" ends the loop
        dst.write(chunk)
        copied += len(chunk)

print(copied, "bytes copied in", -(-copied // CHUNK), "chunks")
print(os.path.getsize("photo.bin") ==
      os.path.getsize("photo_copy.bin"))
with open("photo.bin", "rb") as a, open("photo_copy.bin", "rb") as b:
    print("identical:", a.read() == b.read())
