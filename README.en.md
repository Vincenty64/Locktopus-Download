![Locktopus Morph X — Personal Cryptographic Data Protection System](Docs/Locktopus.svg)

<!-- download-counts -->
**Downloads for this release** · Android APK **0** · Windows ZIP **0** · Dictionaries ZIP **0**

GitHub counts downloads of assets for this release. The download counter refreshes about once an hour.
<!-- download-counts -->

🇵🇱 [Polski](README.md) · 🇬🇧 **English**

[**Download**](#download) · [Security](#data-protection) · [Features](#key-features) · [Security PDF](#security-model-scope-of-protection-and-good-practices) · [Technical guide](#technical-guide) · [Dictionaries](#dictionaries)

**Locktopus Morph X** combines an encrypted document vault with a password manager for Windows and Android. You choose where to store your DAT file, how to unlock it and where to keep your backup.

**Locktopus works without an internet connection.** [Offline use](#privacy-and-offline-use)

## Download

[![Download Locktopus (Windows x64 · ZIP)](Docs/Windows-EN.svg)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.6.0-R1-download/Locktopus-Morph-X-4.6.0-R1-Windows-x64.zip) [![Download Locktopus (Android 11+ · APK)](Docs/Android-EN.svg)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.6.0-R1-download/Locktopus-Morph-X-4.6.0-R1-Android.apk)

**Version 4.6.0** · [R1 release on GitHub](https://github.com/Vincenty64/Locktopus-Download/releases/latest) · [SHA-256 checksums](SHA256.txt)

- **Windows x64 (R1)** — install .NET Desktop Runtime 10 x64 if needed. Extract the entire ZIP archive into one folder and run the EXE from that folder. [Windows setup guide](Docs/Windows-4.6.0-EN.txt)
- **Android 11 or later (R1)** — open the APK on an arm64-v8a or x86_64 device. Select **README** in the app for instructions.

**Back up your DAT file before updating.**

## Check your download (optional)

**You only need the ZIP for Windows or the APK for Android to install Locktopus.** The extra files are for verification. You can skip these steps. If you choose to check, do so before extracting the ZIP or installing the APK.

### 1. Does the download match the published file?

1. Open [SHA256.txt](SHA256.txt) for the same release. Find the line with the exact file name you downloaded.
2. Copy the **64 characters** at the start of that line, without the file name. This is the expected SHA-256 checksum.
3. Choose one method below.

**Windows · Check a ZIP in Locktopus**

1. In a trusted installation, open **Settings → System → Verify ZIP package**.
2. Paste the 64 characters from the ZIP line in SHA256.txt.
3. Click **Select ZIP and verify** and select the downloaded ZIP before extracting it. Locktopus compares the checksums automatically.

**On Android, for an APK**

In a trusted installation of Locktopus, open **Security → Verify APK package**. Paste the checksum, tap **Select APK** and choose the downloaded file. Locktopus compares the values for you. For a first installation, you can check the APK on Windows or use a trusted SHA-256 tool on your phone.

<details>
<summary>First installation without Locktopus? Check a ZIP or APK in PowerShell</summary>

Open PowerShell in the folder containing the download. Run the command for your file. Adjust the name if your browser renamed it.

```powershell
(Get-FileHash -LiteralPath '.\Locktopus-Morph-X-4.6.0-R1-Windows-x64.zip' -Algorithm SHA256).Hash
```

```powershell
(Get-FileHash -LiteralPath '.\Locktopus-Morph-X-4.6.0-R1-Android.apk' -Algorithm SHA256).Hash
```

Compare all 64 characters with the expected checksum. Uppercase and lowercase letters are equivalent.

</details>

- **Match** — the download matches the file described by the list. This alone does not establish who published the list.
- **Mismatch** — do not install the package. Check the version and file name, then download it again from the [release page](https://github.com/Vincenty64/Locktopus-Download/releases/latest).

### 2. Did the publisher sign the checksum list?

If you already have a trusted copy of Locktopus with MorphSignature, you can also verify the list itself.

1. Download **SHA256.txt** and **SHA256.sig** from the same [release](https://github.com/Vincenty64/Locktopus-Download/releases/latest).
2. Open **Settings → Digital signatures → MorphSignature → Verify release**.
3. Select **SHA256.txt** first, then **SHA256.sig**.
4. A valid result confirms the signature on the list. Check the actual ZIP or APK as described in step 1 as well. If the signature is invalid or verification fails, stop and confirm the source before installing.

**What is [Locktopus-PublicKey.txt](Locktopus-PublicKey.txt) for?** It contains the publisher’s public key for independent verification. Locktopus already knows its fingerprint. You do not need to download or import this key, create a personal signing key or open a vault.

<details>
<summary>Publisher key fingerprint for independent verification</summary>

Confirm this fingerprint through a separate trusted channel. It is the SHA-256 digest of the Base64-decoded public key, not the checksum of the text file or the application.

`1C62972B1A8C354469312A3BFD18F3AB33CC2E9F7369FFBAFE592074054CA05A`

</details>

## New in 4.6.0 R1

**MorphSignature** lets you sign a saved vault, password database or backup. Open **Settings → Digital signatures → MorphSignature**. Create a key, open the saved .msk file, then choose **Sign DAT**. Share the DAT with its .sig file. Keep the .msk private. Sign again after editing. You can enable automatic backup signing until the next lock.

To check a file, choose **Check DAT** and select both files. Verify the sender’s public key fingerprint independently before trusting it. A valid signature may still belong to an older copy. To remove trust, select the fingerprint on Windows or tap **Remove trust** below it on Android.

The entry editor warns about repeated passwords and TOTP secrets when saving. Both platforms use KeePassXC.Kdbx 0.5.3. Windows also uses libsodium 1.0.23.

## Key features

- 🔒 **Vault** — store scanned contracts, photos and other documents in an encrypted file.
- 🔑 **Password database** — organise accounts into groups, add URLs, custom fields and attachments, and review earlier field values when entry history is enabled.
- 🎲 [**Generators**](#password-generator-and-morphtrainer) — generate passwords and passphrases, combine syllables with MorphSyllable or create short stories with MorphPhrase.
- ⏱ **TOTP codes** — generate time-based login codes. Storing the TOTP secret alongside the password gives anyone with access to the unlocked database both factors.
- 📂 **KDBX import** — import entries from KeePassXC or KeePassDX. Keep the original until you have checked the entries and attachments.

## Privacy and offline use

Locktopus encrypts and decrypts data on your device. With your DAT file and any required keys available locally, you can open your vault, edit your password database, generate passwords and TOTP codes, and create local backups while offline.

### Opening a website from an entry

Saving a URL or viewing a password entry does not connect to the website. To visit the site, select **Open** next to the address on Windows or **Open website** on Android.

Locktopus passes the **full URL** to the operating system. Windows opens it in your default browser. Android opens it in a browser or an app associated with the link. That browser or app handles the connection to the website.

Locktopus does not add your username, password, TOTP code or notes from other fields to the URL or automatically fill in the sign-in form. If the URL itself contains sensitive information such as a one-time sign-in token, the app opening the link receives it as part of the address.

This feature supports `https://` and `http://` addresses. For unencrypted HTTP links, Locktopus displays a warning and asks for confirmation. Before entering your password, check the domain name and make sure the site uses HTTPS.

## Data protection

### File and session protection

- **Database access.** Argon2id processes your password with a random salt. Depending on the protection profile, you can also require a key file or a minimum number of shares. HKDF derives separate keys for different tasks.
- **Encryption and integrity.** XChaCha20-Poly1305 encrypts the contents and detects changes to protected data. Full verification also checks a BLAKE2b hash tree.
- **Morph Memory Shield.** Locktopus protects session keys and keeps selected fields, including usernames, passwords and notes, encrypted in memory. Displaying, editing or copying a value requires briefly decrypting it. Passwords on the clipboard and exported documents need separate protection.
- **Window protection on Windows.** You can enable protection against screenshots and screen recording in Settings. Its effectiveness depends on the operating system and capture tool.

### Screenshots on Android

Go to **Settings → Privacy and clipboard → Screenshots**, choose a mode and save your changes.

- **Always block** — the default setting uses Android’s `FLAG_SECURE` to restrict screenshots and screen recording.
- **Allow for this session** — you can take screenshots until you lock the app, switch to another app or turn off the screen. Protection then resumes automatically.
- **Always allow** — permission stays active even after you restart the app. To restore protection, select **Always block** and save your changes.

**Both options that allow screenshots also allow recording visible passwords, codes and documents.** Use fictional data for demonstrations.

### How does Adi Shamir’s secret sharing scheme work?

You can split an additional key into **2 to 255 shares** and choose how many are needed to open the file. With **3 of 5**, enter your password and select any three distinct shares from the same set.

[How secret sharing works, with examples, graphs and setup instructions](Docs/Shamir-EN.md)

### Calibrating Argon2id on your device

In **Settings**, run a timing test with sample data. Locktopus uses the measured time and your target duration to suggest a number of Argon2id passes. You decide whether to apply the result.

If you use both a computer and a phone, test your settings on the less powerful device too. Changing the profile in Settings leaves existing files unchanged.

### Event log

Enable logging to see when an entry was added, edited or moved to the recycle bin. The encrypted local log retains up to **250 recent events**.

It may include filenames, file locations, entry titles and the names of changed fields. Keep passwords and other secrets out of these names and titles.

### MorphRecovery — recovering access

Open the security settings of an unlocked vault or database and select **MorphRecovery**. Save the cards as a PDF or print them, complete activation and test recovery without changing your password.

MorphRecovery generates a random recovery secret independent of your password. Prepare separate sets of cards for the vault and the database inside it.

- **Standard** — one card holds the entire secret. That card and the matching DAT file are enough to recover access, even if you normally use a password and several shares.
- **Shamir** — each card holds one share of the recovery secret. If you already use shares to open the file, the app uses the same total and threshold for the cards. Otherwise, you choose both values.

To keep recovery available after losing one card, choose a threshold below the total number of cards. A three-of-three setup requires all three.

**A two-of-three example.** Keep one card in a home safe, store another in a bank deposit box and give the third to someone you trust. If you lose the first card, the other two still work. Any pair will do. Two copies of the same card count as one share.

**How should you store the cards?** Anyone with the DAT file and enough cards can set a new password without knowing the old one. Store the cards separately. If a single PDF contains the entire set, anyone with access to that PDF already has all the shares.

When you open a file normally, any shares required by your protection profile serve as an additional safeguard alongside your password. MorphRecovery cards form a separate set used for recovery.

> [!IMPORTANT]
> Make a fresh DAT backup after activating recovery. Cards can restore access to a file you still have. They cannot recreate lost documents. There is no central password reset.

## How an embedded database works

You can start with a standalone password database. To keep scanned documents and account details in one file, place the database inside a vault and give it a separate password.

![Two layers of protection. One password opens Home.dat and its documents. A second password unlocks the database inside.](Docs/Vault-EN.svg)

Opening **Home.dat** gives you access to your documents. The embedded database stays locked until you unlock it separately. Adding an existing database to the vault creates a copy. Editing that copy updates the vault file and leaves the original database unchanged.

**Working across devices.** Transfer the current DAT file to the second device and make sure you have access to any required keys. Installing the app alone does not transfer your data. Check that you have the latest copy before editing.

## Password generator and MorphTrainer

For a password you usually paste into a sign-in form, generate a random string of **16 to 64 characters**. If you often type it by hand, try a passphrase of **4 to 50 words**. Both modes use a cryptographic random number generator.

**MorphSyllable** combines syllables into pronounceable words. **MorphPhrase** builds short stories. Choose a language and style, set the sentence and word counts, select a separator and optionally add digits or a special character.

The estimate in bits reflects how the generator selected the result and helps you compare settings.

**MorphTrainer** helps you memorise a password. Review the full password, practise recalling it in sections and then type it from memory.

Preserve capitalisation and actual spaces, but leave out any extra spacing the trainer uses to make the text easier to read.

## Advanced features

Expand a topic to find settings that suit your devices and the way you work.

<details>
<summary><strong>Advanced data protection</strong> · Profiles, DAT size masking and key rotation</summary>

**Choosing a profile.** Before creating a vault or database, decide what you want to require each time you open it.

| Profile | Requirements |
|---|---|
| Standard | A password is sufficient. |
| Advanced | You need a password plus a key file or shares. |
| Maximum, Ultra, Extreme | You need a password and the required number of shares. Each successive profile increases the memory and time needed to open the file. |
| Custom | You choose the protection parameters yourself. |

**DAT size masking.** Locktopus can pad the file to make it harder to estimate how much data it contains. The file can grow in steps, for example 16 MiB at a time, or occupy a fixed capacity from the start. The file system still shows its name, total size and modification time.

**Full key rotation.** If you suspect someone has learned your password and copied your file or key, you can re-encrypt the data with new keys. Make a backup and check available space first. Older copies can still be opened with their original credentials.

</details>

<details>
<summary><strong>Session security</strong> · Windows Hello, biometrics, automatic locking and clipboard controls</summary>

**Device unlock.** After opening the file with your regular credentials, you can set up Windows Hello on your computer or biometrics on Android if your device and protection profile support them. Configure access to an embedded database separately. Before switching devices, check that you can still open the file with your password and any required keys.

**Automatic locking.** Choose how soon Locktopus locks after you switch to another application. On Windows, you can also enable locking when you disconnect the selected drive containing your key.

**Clipboard and password visibility.** Adjust how long passwords stay visible and how copying works. Android may delay clipboard clearing until you return to the app. If the system stops the app first, the copied value may remain on the clipboard.

**Protection status.** On Windows, you can check whether the system allowed Locktopus to lock key buffers in memory. If you see a warning, open the security settings for the affected file and review the message.

</details>

<details>
<summary><strong>Backups, integrity and data transfer</strong> · Travel copies, revisions and incremental saves</summary>

**Automatic backups.** On Windows, use the backup and write settings to enable a backup before each change and choose a destination folder. Check that you can open a backup on your second device.

**Travel copy.** Select the accounts you need and create a separate DAT file with its own credentials. It contains entry names, categories, usernames, passwords and website addresses. Arrange separate access to any one-time codes you need for sign-in. Keep a full backup of the database.

**Revisions and integrity.** Revision numbers help you track the order of saves. Integrity checks detect damage, but an older copy can also pass. If you made different edits on your phone and computer, keep both files under separate names and compare entries before overwriting either copy.

**Incremental saves.** Locktopus can reuse unchanged encrypted fragments of a DAT file. Full key rotation requires rewriting the entire file. A cloud provider may upload the whole file even after a small edit.

**Windows package verification.** Paste the [checksum](SHA256.txt) for the entire ZIP into **Settings → System → Verify ZIP package**. Select the archive to compare checksums automatically. The EXE has a different checksum.

</details>

<details>
<summary><strong>Password management</strong> · Search, history, recycle bin and KDBX export</summary>

**Organising entries.** Use categories, tags, favourites and due dates. On Windows, press **Ctrl+F** and try `#home`, `login:anna` or `url:example.org` to narrow the results.

**History and recycle bin.** If you accidentally change a field, check the entry history. Deleted entries remain in the recycle bin until you empty it. Restoring earlier field values does not restore previous attachment contents.

**KDBX export.** To move data to KeePassXC or KeePassDX, export your database to KDBX. The export includes active entries, groups and custom fields. History, the recycle bin, Morph tags, favourites and due dates remain in the original DAT database. Review notes and custom fields before sharing the file.

</details>

<a id="security-whitepaper"></a>

## Security model, scope of protection and good practices

**Locktopus Morph X 4.6.0 R1 · Windows x64 and Android · 17 pages**

What should you do if you lose a phone, expose a MorphRecovery card or find conflicting DAT copies? This guide helps you assess what someone could have read and which credentials to change first.

It includes two ways to distribute Shamir shares, a recovery exercise without your main device and a review checklist. The guide explains the limits of protection in R1. It is not an independent security audit.

[**Download the English PDF**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Security-4.6.0-R1-EN.pdf) · [Pobierz PDF po polsku](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Security-4.6.0-R1-PL.pdf)

## Technical guide

**Release 4.6.0 R1 · Windows x64 and Android · 27 pages**

Anna creates a database on her laptop and opens it on her phone. How does the app check her DAT password without storing its text? Follow the process step by step to see how the salt, Argon2id and the master key work together. Learn how a password change differs from full key rotation and practise recovery with fictional data.

[**Download the English PDF**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.6.0-EN.pdf) · [Pobierz PDF po polsku](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.6.0-PL.pdf)

## Dictionaries

[**Download all six dictionaries (ZIP)**](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.6.0-R1-download/Locktopus-Slowniki.zip) · [Dictionary checksums](Slowniki/SHA256.txt)

Extract the archive and select the TXT file for your generator in the app. You can also **build your own dictionary** by copying an example, adding words or syllables and saving it as UTF-8. For MorphPhrase, preserve the category names and semicolons used in the sample, such as `kto;baker`.

- **MorphPhrase – stories** · [PL · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphPhrase-PL-500.txt) · [EN · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphPhrase-EN-500.txt)
- **MorphSyllable – syllables** · [PL · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphSyllable-PL-500.txt) · [EN · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphSyllable-EN-500.txt)
- **Passphrases** · [Phrase_pl.txt](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/Phrase_pl.txt) · [Phrase_en.txt](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/Phrase_en.txt)

## Author and licence

**Witold Parafiniuk** created Locktopus Morph X and retains the rights to the software. Private, non-commercial home use is free. Commercial, business or professional use requires the author’s permission. Third-party components remain subject to their own licences.

The source code is not publicly available. You can request access from the author to review it.

Locktopus Morph X has not undergone an independent security audit.
