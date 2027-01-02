#!/usr/bin/env python3
"""Checks a signed list and its four files before they are published.

usage: check.py FILES-FOLDER NOTES-OUTPUT     Prints the version. Reads release/porter.json and release/update-key.txt.
"""
import base64, hashlib, json, os, re, subprocess, sys, tempfile

KINDS = {"windows-x64": "Porter-{}-setup.exe", "mac-universal": "Porter-{}.dmg", "linux-x64": "porter_{}_amd64.deb", "linux-server-x64": "porter-server_{}_amd64.deb"}
HERE = os.path.dirname(os.path.abspath(__file__))


def signed_by(key, message, signature):
    """Whether this Ed25519 key signed the message, according to openssl."""
    with tempfile.TemporaryDirectory() as d:
        paths = {"key": bytes.fromhex("302a300506032b6570032100") + key, "message": message, "signature": signature}
        for name, data in paths.items():
            with open(f"{d}/{name}", "wb") as f:
                f.write(data)
        return subprocess.run(["openssl", "pkeyutl", "-verify", "-pubin", "-keyform", "DER", "-inkey", f"{d}/key", "-rawin", "-in", f"{d}/message", "-sigfile", f"{d}/signature"], capture_output=True).returncode == 0


def main(folder, notes):
    with open(f"{HERE}/porter.json", "rb") as f:
        given = json.load(f)
    with open(f"{HERE}/update-key.txt") as f:
        keys = [base64.b64decode(line, validate=True) for line in f.read().split()]
    text, signature = given["release"].encode(), base64.b64decode(given["signature"], validate=True)
    if not any(signed_by(key, b"porter-update-v1\n" + text, signature) for key in keys):
        sys.exit("The list is not signed with one of the two keys.")
    release = json.loads(text)
    version = release["version"]
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        sys.exit("The version is not a version.")
    expected = {kind: name.format(version) for kind, name in KINDS.items()}
    if {kind: file["name"] for kind, file in release["files"].items()} != expected:
        sys.exit("The list does not name exactly the four installers of its version.")
    if sorted(os.listdir(folder)) != sorted(expected.values()):
        sys.exit(f"The folder has other files than the list: {sorted(os.listdir(folder))}")
    for file in release["files"].values():
        with open(f"{folder}/{file['name']}", "rb") as f:
            data = f.read()
        if (len(data), hashlib.sha256(data).hexdigest()) != (file["size"], file["sha256"]):
            sys.exit(f"{file['name']} is not the file that was signed.")
    with open(notes, "w") as f:
        f.write("\n".join(f"- {note}" for note in release["notes"]) + "\n\nSHA-256 checksums:\n\n")
        f.writelines(f"- `{file['name']}`\n  `{file['sha256']}`\n" for file in release["files"].values())
    print(version)


main(*sys.argv[1:])
