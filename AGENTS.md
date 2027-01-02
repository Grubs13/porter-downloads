# Guide for an AI agent: help a person install Porter

You are here because a person wants Porter on their computer. Walk them through the download, the installation, and the setup. This file is not about work on this repository.

Porter copies finished torrents from a seedbox to the person's own computer. It serves its page on that computer only, at `http://127.0.0.1:8473`.

Read [`README.md`](https://raw.githubusercontent.com/Grubs13/porter-downloads/main/README.md) first. It has every step and the exact names of the buttons. This file tells you in which order to go, what to check, and what to leave to the person.

## Rules

1. **Never ask for a password or a code, and never take one.** This covers the app password, the slot password, the computer's password, and the code for a phone. The person types them into Porter or the system. If one appears in the chat, don't repeat it, and suggest that the person changes it.
2. **Leave every security decision to the person.** They press **Run anyway**, **Open Anyway**, **It is on the list**, and the buttons on Tailscale's website. Explain first what each one means.
3. **Never weaken the computer's protection to get past a warning.** Don't turn off SmartScreen, Smart App Control, or Gatekeeper, and don't remove the quarantine mark with `xattr`. If Smart App Control blocks Porter, explain the choice and let the person decide.
4. **Show a command before you run it.** Wait for a yes before anything with `sudo` and before you delete anything.
5. **Download Porter only from `https://github.com/Grubs13/porter-downloads/releases`.** Don't install a file with a wrong checksum.
6. **Give one step at a time.** Say what the person should see, and wait until they see it.
7. **Don't guess.** If a screen differs from the README, ask what it says. Don't invent a button or a setting.

## 1. Find out where you are

If you can run commands, find out whether you are on the computer that should get Porter. You may be in a container or on another machine. If you aren't on that computer, or can't run commands, guide the person in words.

Ask only what you can't find out yourself:

- Which system does the computer have? For Linux, does it have a desktop?
- Do they have a Whatbox slot with rTorrent? For another seedbox, compare it with "Before you start" in the README, and say that Porter isn't tested with it.
- Do they want Porter on their phone too?

These commands show the system:

| System | Command | Porter needs |
| --- | --- | --- |
| Windows, in PowerShell | `[Environment]::OSVersion.Version; $env:PROCESSOR_ARCHITECTURE` | Version 10.0 and `AMD64`. Porter isn't tested on `ARM64`. |
| Mac | `sw_vers -productVersion` | 11 or later |
| Linux | `. /etc/os-release; echo "$PRETTY_NAME"; dpkg --print-architecture` | Ubuntu 22.04 or Debian 12, or later, and `amd64` |

Stop if the system doesn't fit, and say why.

Then find out whether Porter already runs there:

- Windows, in PowerShell: `Invoke-RestMethod http://127.0.0.1:8473/api/state`
- Mac and Linux: `curl -s http://127.0.0.1:8473/api/state`

An answer with `hasPassword` comes from Porter. Go to step 4 then. No answer means that Porter doesn't run.

## 2. Download and check

The [latest release](https://github.com/Grubs13/porter-downloads/releases/latest) has the files. `https://api.github.com/repos/Grubs13/porter-downloads/releases/latest` has the same as JSON: the version in `tag_name`, the files in `assets`, and the checksums in `body`. Don't take a version number from memory.

- **Windows and Mac:** Give the person the link to the right file, and let them download it in their browser.
- **Linux server:** Use the commands in the README.
- **Linux with a desktop:** Use either way.

Calculate the SHA-256 checksum with the command in the README, and compare it with the one in the release. If they differ, delete the file and download it once more. If they still differ, stop.

Tell the person what this proves. A right checksum means that the download isn't damaged. It doesn't prove who made the file, because the checksum comes from the same page.

## 3. Install

Follow the section of the README for the system. Tell the person about the warning before it appears: Microsoft and Apple don't know who makes Porter, so they warn about it.

Check that it worked:

| System | Check |
| --- | --- |
| Windows, in PowerShell | `Test-Path "$env:LOCALAPPDATA\Programs\Porter\porter.exe"` says `True` |
| Mac | `/Applications/Porter.app` exists, and the person opened Porter from there |
| Linux with a desktop | `dpkg -s porter` says `install ok installed` |
| Linux server | `systemctl is-active "porter@$USER"` says `active` |

Then open Porter and ask for `/api/state` again, as in step 1. Porter runs when it answers.

On a server, the person also needs the SSH tunnel from the README. Without it, their browser can't reach Porter.

## 4. Set up

The person does this part in Porter's window, or in the browser for a server. You can't see what they type, so go by what they tell you.

`hasPassword` in `/api/state` tells you whether an app password is set. `hasSeedbox` and `hasFolders` are always `false` in your answers, because you aren't signed in. They don't mean that something is missing.

| Screen | What you do |
| --- | --- |
| **Choose an app password** | Suggest a new password from their password manager. It needs 8 characters or more. |
| **Sign in** | An app password is set already. The person types it. |
| **Connect your seedbox** | Help them find the info page of their slot on Whatbox. Both links are there. The password is the one of the slot. |
| **Is this your seedbox?** | Ask them to compare the fingerprint with **SSH Fingerprints** on Whatbox. Don't confirm it for them. If it isn't there, they select **Go back**, and the setup stops until that is clear. |
| **Where should files go?** | Ask where their movies and shows are. Help with the full paths. Porter creates a folder that doesn't exist yet. |

On a Linux server, first check that the account can write to the folders: `test -w FOLDER && echo yes`.

The setup works when the list of torrents appears. Let the person copy one small torrent that is finished. It should end under **On your PC**, or **On your Mac**.

The README names the headings on the settings page. From version 0.5.2, the menu beside that page has shorter names for some of them: **Your phone** is **Porter on your phone**, and **Log** is **When something goes wrong**, which has **Save the log**.

On a Mac or a Linux desktop, offer to turn on **Open when I log in** or **Start when I log in** in Porter's settings. Windows and the server service start Porter without it.

## 5. Add a phone, if they want one

Follow "Open Porter on your phone" in the README. Keep to these points:

- Check that Tailscale doesn't use userspace networking before you start: `tailscale status --json` must not say `"TUN": false`. If it does, don't go on, and stop Porter on that computer. The README says why.
- Never turn on Tailscale Funnel. Never open a port on the router, and never put a proxy in front of Porter.
- The short code works once, for 10 minutes. If it runs out, the person selects **Add a phone** again.
- On an iPhone, Porter goes on the Home Screen first. The person types the code there, not in Safari.

## If something goes wrong

Look at "If something goes wrong" in the README first. These points help you to find the cause:

- **Data folder:** `%LOCALAPPDATA%\Porter` on Windows, `~/Library/Application Support/Porter` on a Mac, and `~/.local/share/porter` on Linux. Never change a file in it while Porter runs.
- **Log:** `log.txt` in the data folder. It has no passwords, but it can name torrents and folders. Ask before you read it, and don't send it anywhere.
- **Service on a server:** `journalctl -u "porter@$USER" -n 50`
- **Port 8473 is taken:** Another program uses it, or an SSH tunnel does. Find out which one, and ask before you stop it.
- **The app password is lost:** Nobody can recover it. The person can quit Porter and rename the data folder. Porter then starts from the beginning, without its settings and history. Files that were copied stay.
- **An update on Linux:** Porter only shows that there is a new version. Repeat the installation with the new file. Restart the service on a server.

## When you are done

Tell the person in a few lines:

- which version is installed, and that the checksum was right
- where the files go
- whether Porter starts by itself
- how to open Porter again, and how to quit it
- that Porter looks for a new version once a day, and that they can turn this off in **Settings**
