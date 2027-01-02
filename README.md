# Porter

Porter copies finished torrents from a seedbox to your own computer and checks every byte. This repository holds only the installers.

- [Before you start](#before-you-start)
- [Download](#download)
- Install on [Windows](#install-on-windows), a [Mac](#install-on-a-mac), [Linux with a desktop](#install-on-linux-with-a-desktop), or a [Linux server](#install-on-a-linux-server)
- [Set up Porter](#set-up-porter)
- [Open Porter on your phone](#open-porter-on-your-phone)
- [If something goes wrong](#if-something-goes-wrong)
- [Uninstall](#uninstall)
- [Updates](#updates)

## Let an AI agent walk you through it

Paste this into your agent, such as Claude Code:

> Read https://raw.githubusercontent.com/Grubs13/porter-downloads/main/AGENTS.md and walk me through the download, installation, and setup of Porter.

[`AGENTS.md`](AGENTS.md) tells the agent what to check, what to leave to you, and never to ask for your passwords.

## Before you start

You need three things:

- **A Whatbox slot that runs rTorrent.** Porter is made for [Whatbox](https://whatbox.ca) and tested only with it. Another seedbox can work if it offers SFTP with a password, and rTorrent's XML-RPC at an `https://` address with the same username and password.
- **The password of your slot.** It can be different from the password of your Whatbox account.
- **A computer that stays on and awake.** Porter copies only while the computer runs.

## Download

Take the file for your system from the [latest release](https://github.com/Grubs13/porter-downloads/releases/latest):

| System | File |
| --- | --- |
| Windows 10 and 11 | `Porter-VERSION-setup.exe` |
| Mac with macOS 11 or later, Apple or Intel | `Porter-VERSION.dmg` |
| Ubuntu 22.04 or Debian 12, or later, with a desktop | `porter_VERSION_amd64.deb` |
| The same systems without a screen, such as a server | `porter-server_VERSION_amd64.deb` |

The Linux files are for 64-bit Intel and AMD processors, not for ARM. You don't need `porter.json` or the source code files.

Neither Microsoft nor Apple knows who makes Porter, so Windows and macOS warn you the first time. Every release shows the SHA-256 checksum of each file, so that you can check your download.

To check it, run the command for your system in the folder with the file. Put the real version in place of `VERSION`. The result must be the same as the checksum on the release page. Capital letters make no difference.

| System | Command |
| --- | --- |
| Windows, in PowerShell | `Get-FileHash Porter-VERSION-setup.exe` |
| Mac, in Terminal | `shasum -a 256 Porter-VERSION.dmg` |
| Linux | `sha256sum porter_VERSION_amd64.deb` |

If the checksums differ, delete the file and download it again. Don't open it.

## Install on Windows

1. Open `Porter-VERSION-setup.exe`.
2. If Windows says that it protected your PC, select **More info**, then **Run anyway**.
3. Follow the installer. It needs no administrator rights.
4. Leave **Open Porter now** ticked and finish.

Porter now starts with Windows and has an icon by the clock. The icon can be behind the small up arrow.

On some Windows 11 PCs, Smart App Control blocks Porter without a **Run anyway** button. Windows [can't allow a single app](https://support.microsoft.com/windows/smart-app-control-faq-285ea03d-fa88-4d56-882e-6698afdb7003) there. You would have to turn Smart App Control off for the whole PC, which also removes its protection against other apps.

## Install on a Mac

1. Open `Porter-VERSION.dmg`.
2. Drag **Porter** onto **Applications**.
3. Open Porter from your Applications folder, not from the disk image. macOS refuses to open it the first time. Close that message, and don't move Porter to the Trash.
4. Open **System Settings**, then **Privacy & Security**, and scroll down to **Security**.
5. Next to the message about Porter, select **Open Anyway**. The button is there for about an hour after step 3.
6. Confirm with your Mac password.

On macOS 11 and 12, the button is in **System Preferences**, under **Security & Privacy**, then **General**. Apple describes these steps in [Open a Mac app from an unknown developer](https://support.apple.com/guide/mac-help/open-a-mac-app-from-an-unidentified-developer-mh40616/mac).

Porter has an icon in the menu bar. It doesn't start by itself yet. To change that, open Porter's **Settings** after the setup and turn on **Open when I log in**.

## Install on Linux with a desktop

1. Open a terminal in the folder with the file.
2. Install the package. Put the real version in place of `VERSION`:

	```sh
	sudo apt install ./porter_VERSION_amd64.deb
	```

3. Open **Porter** from your apps.

Porter doesn't start by itself yet. To change that, open Porter's **Settings** after the setup and turn on **Start when I log in**. GNOME shows Porter's icon only with an extension for such icons. Without it, open Porter again to get its window back.

Porter can't replace itself on Linux. For a new version, download the new file and repeat these steps. Your settings stay.

## Install on a Linux server

Porter runs here as a service and has no window. You set it up in a browser on another computer.

> [!WARNING]
> Don't run Porter next to a Tailscale that uses userspace networking, which is usual in containers. Every device in your Tailscale network then reaches Porter's sign-in page, even with phone access off. In that case, `tailscale status --json` shows `"TUN": false`.

1. Sign in to the server with the account that Porter should run as. Don't use `root`. The account must be able to write to your media folders.
2. Download the newest package and compare its checksum with the release page:

	```sh
	cd /tmp
	release=$(curl -fsSL https://api.github.com/repos/Grubs13/porter-downloads/releases/latest)
	url=$(echo "$release" | grep -o 'https://[^"]*/porter-server_[0-9.]*_amd64\.deb')
	file=${url##*/}
	curl -fLO "$url"
	echo "$release" | grep -q "$(sha256sum "$file" | cut -c1-64)" && echo "The checksum is right." || echo "WRONG CHECKSUM. Do not install this file."
	```

3. If the checksum is right, install the package and start the service:

	```sh
	sudo apt install "./$file"
	sudo systemctl enable --now "porter@$USER"
	```

4. Check that `systemctl status "porter@$USER"` says `active (running)`.
5. On your own computer, open a tunnel to the server. Put your account and your server's name in place of `NAME@SERVER`:

	```sh
	ssh -L 8473:127.0.0.1:8473 NAME@SERVER
	```

6. Leave that terminal open, and open `http://127.0.0.1:8473` in your browser. Porter answers only on the server itself, so the server's own address doesn't work.

If Porter also runs on your own computer, quit it before you open the tunnel. Both use port 8473.

For a new version, repeat steps 1 and 2. Then install it and restart the service:

```sh
sudo apt install "./$file"
sudo systemctl daemon-reload
sudo systemctl restart "porter@$USER"
```

Your settings stay, and a copy that isn't finished goes on from where it stopped.

## Set up Porter

Porter asks for these things the first time you open it:

1. **Choose an app password.** It keeps other people out of Porter and needs at least 8 characters. Use a new one, not your Whatbox password. Porter can't tell you this password later, so save it in your password manager.
2. **Connect your seedbox.** Open your slot's info page on Whatbox. Copy the **SFTP link** and the **rTorrent RPC Endpoint** from there into Porter. Type the password of your slot and select **Connect**.

	| Field | Looks like |
	| --- | --- |
	| SFTP link | `sftp://you@server.whatbox.ca` |
	| rTorrent RPC Endpoint | `https://rtorrent.example.box.ca/xmlrpc` |

3. **Check that it is your seedbox.** Porter shows a fingerprint and hasn't sent your password yet. On the same Whatbox page, scroll to **SSH Fingerprints**. If one of the SHA256 lines is exactly the same, select **It is on the list**. If none is, select **Go back**.
4. **Choose where files go.** Porter ticks folders that look like media folders, such as `Movies` and `TV`. Untick what it shouldn't use, or select **Add a folder** and type the full path. Then select **Save folders**.

The path has to be complete, such as `D:\Plex\Movies`, `/Volumes/Plex/Movies`, or `/media/plex/Movies`. Porter refuses folders that belong to the system or to other programs.

Porter now shows the torrents on your seedbox. To try it, pick a small one that is finished and select **Copy to your PC** or **Copy to your Mac**.

- Torrents that you add with **Add torrent** in Porter copy by themselves once the seedbox has them.
- All other torrents wait until you copy them.
- Programs in a torrent stay on the seedbox until you allow them for that torrent.
- When you close the window, Porter goes on copying. To end it, select **Quit** in the menu of its icon.

## Open Porter on your phone

Your phone reaches Porter through [Tailscale](https://tailscale.com), a free app that connects your own devices privately. You change nothing on your router.

1. [Install Tailscale](https://tailscale.com/download) on the computer with Porter, and sign in.
2. On Tailscale's [Machines page](https://console.tailscale.com/admin/machines), give the computer a name that says nothing about you, such as `home`. The name goes on a public list in step 4. If you change it later, you have to add your phone again.
3. In the same menu, select **Disable key expiry**, so that Tailscale doesn't sign the computer out after some months.
4. In Porter on the computer, open **Settings**. Under **Porter on your phone**, select **Turn on**.
5. The first time, Porter sends you to Tailscale's website. Allow only HTTPS certificates there. If the page also offers Funnel, leave it off, because Funnel makes things public on the internet.
6. Install Tailscale on your phone, sign in with the same account, and allow the VPN.
7. In Porter on the computer, select **Add a phone** and type your app password. Porter shows a square code and a short code. The short code works once, for 10 minutes.
8. Point the phone's camera at the square code, open the link, and follow the page on the phone.

On an iPhone, open the link in Safari and add Porter to your Home Screen before you type the short code. The sign-in of a Home Screen app can be separate from Safari's.

On Linux, Tailscale may not let your account turn this on. Run `sudo tailscale set --operator=$USER` once, then try again.

If you lose the phone, open **Settings** in Porter on the computer and select **Remove** next to it. Then remove the phone on Tailscale's Machines page too.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| The seedbox refused the username or password | Use the password of your slot. It can be different from your account password. |
| The RPC address must start with `https://` | Copy the whole **rTorrent RPC Endpoint** from your slot's info page. |
| Your seedbox's identity has changed | Whatbox may have moved your slot. Compare the new fingerprint with **SSH Fingerprints** on your slot's info page before you go on. |
| The folder belongs to the system or to other programs | Choose a folder that is only for your files. |
| Porter cannot create or write to the folder | Give your account the right to write there, or choose another folder. |
| On Windows, Porter opens in your browser | Run the installer again. It adds the part of Windows that draws the window. |
| Your phone doesn't open Porter | Check that Tailscale is on, on both devices, and that the computer is awake. On Windows and a Mac, someone has to be signed in there. |

For anything else, open **Settings** in Porter and select **Save the log**. Your passwords are never in it. Names of torrents and folders can be, so read it before you share it.

## Uninstall

If you use Porter on your phone, first open **Settings** in Porter and select **Turn off** under **Porter on your phone**. The files that you copied stay on every system.

- **Windows:** Remove Porter in the Windows settings, under **Apps**. The uninstaller asks whether to delete your settings too.
- **Mac:** Turn off **Open when I log in** in Porter's settings and quit Porter. Then move it from Applications to the Trash. Your settings are in `~/Library/Application Support/Porter`.
- **Linux with a desktop:** Turn off **Start when I log in** in Porter's settings and quit Porter. Then run `sudo apt remove porter`. Your settings are in `~/.local/share/porter`.
- **Linux server:** Run `sudo systemctl disable --now "porter@$USER"`, then `sudo apt remove porter-server`. Your settings are in `~/.local/share/porter`, and the key for the saved password is in `/etc/porter`.

## Updates

You download the first version yourself. On Linux, you also install each later one yourself, as described in the installation steps.

After that, Porter looks for a new version once a day. It installs one only when you press Update, and only if its signature is right. `porter.json` in each release is the signed list that it checks.

## How a version gets here

The maker signs the list of files on a Mac. A pull request then brings that list as `release/porter.json`, and the installers wait in a branch named `files-VERSION`. GitHub checks the signature and every file, and publishes the release when the pull request is merged. `release/check.py` has the checks.
