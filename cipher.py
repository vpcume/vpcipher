import argparse

s = "qwertyuiopasdfghjklzxcvbnm"
alphabet = "abcdefghijklmnopqrstuvwxyz"
mapi = []
parser = argparse.ArgumentParser(description="Encode or decode text using a rotating cipher.")
parser.add_argument("action", choices=["encode", "decode"], help="Action to perform: encode or decode")
parser.add_argument("text", nargs="?", help="Text to encode or decode")
parser.add_argument("--file", help="File to read text from (optional)")
args = parser.parse_args()

for i in range(len(s)):
    mapi.append(s)
    s = s[1:] + s[0]

def encode(text):
    counter = 0
    result = ""
    for i, v in enumerate(text):
        if v not in alphabet:
            result += v
            continue
        result += mapi[counter][alphabet.index(v)]
        counter += 1
        if counter == 26:
            counter = 0
    return result

def decode(text):
    counter = 0
    result = ""
    for i, v in enumerate(text):
        if v not in alphabet:
            result += v
            continue
        result += alphabet[mapi[counter].index(v)]
        counter += 1
        if counter == 26:
            counter = 0
    return result

if args.file:
    with open(args.file, "r") as f:
        file_text = f.read().splitlines()
    if args.action == "encode":
        for line in file_text:
            print(encode(line.lower()))
    elif args.action == "decode":
        for line in file_text:
            print(decode(line.lower()))
else:
    if args.action == "encode":
        print(encode(args.text.lower()))
    elif args.action == "decode":
        print(decode(args.text.lower()))