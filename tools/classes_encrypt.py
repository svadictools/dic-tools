#!/usr/bin/env python3
"""Encrypt the Classroom Lookup class list for the DIC Tools site.

The class list (instructor names) is kept in index.html only in encrypted form
(window.DIC_CLASSES_ENC). The page asks the DIC Student Worker Schedule helper
for the key (?type=ckey&key=<admin password>) after the staff login.

Usage: python3 tools/classes_encrypt.py <base64 key from the helper's CLASSES_KEY> classes.json
Prints the <script id="dic-classes"> line to paste into preview/index.html.
Never commit the key or the plain JSON.
"""
import sys, json, os, base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
key = base64.b64decode(sys.argv[1])
data = json.dumps(json.load(open(sys.argv[2])), separators=(',', ':')).encode()
iv = os.urandom(12)
ct = AESGCM(key).encrypt(iv, data, None)
blob = {'iv': base64.b64encode(iv).decode(), 'ct': base64.b64encode(ct).decode()}
print('<script id="dic-classes">window.DIC_CLASSES_ENC=' + json.dumps(blob) + ';</script>')
