# Porter

Porter copies finished torrents from a seedbox to your own computer and checks every byte. This repository holds only the installers.

Take the file for your system from the [latest release](https://github.com/Grubs13/porter-downloads/releases/latest):

| System | File |
| --- | --- |
| Windows 10 and 11 | `Porter-VERSION-setup.exe` |
| Mac with macOS 11 or later, Apple or Intel | `Porter-VERSION.dmg` |
| Ubuntu 22.04 or Debian 12, or later, with a desktop | `porter_VERSION_amd64.deb` |
| The same systems without a screen, such as a server | `porter-server_VERSION_amd64.deb` |

Neither Microsoft nor Apple knows who makes Porter, so Windows and macOS warn you the first time. Every release shows the SHA-256 checksum of each file, so that you can check your download.

After that, Porter looks for a new version once a day. It installs one only when you press Update, and only if its signature is right. `porter.json` in each release is the signed list that it checks.

## How a version gets here

The maker signs the list of files on a Mac. A pull request then brings that list as `release/porter.json`, and the installers wait in a branch named `files-VERSION`. GitHub checks the signature and every file, and publishes the release when the pull request is merged. `release/check.py` has the checks.
