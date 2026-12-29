![Locktopus Morph X — Personal Cryptographic Data Protection System](Docs/Locktopus.svg)

🇵🇱 [Polski](README.md) · 🇬🇧 **English**

[**Download**](#download) · [Security](#data-protection) · [Features](#key-features) · [Security PDF](#security-model-scope-of-protection-and-good-practices) · [Technical guide](#technical-guide) · [Dictionaries](#dictionaries)

**Locktopus Morph X** combines an encrypted document vault with a password manager for Windows and Android. You choose where to store your DAT file, how to unlock it and where to keep your backup.

**Locktopus works without an internet connection.** [Offline use](#privacy-and-offline-use)

## Download

[![Download Locktopus (Windows x64 · ZIP)](Docs/Windows-EN.svg)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.5.2-R1-download/Locktopus-Morph-X-4.5.2-R1-Windows-x64.zip) [![Download Locktopus (Android 11+ · APK)](Docs/Android-EN.svg)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.5.2-R1-download/Locktopus-Morph-X-4.5.2-R1-Android.apk)

**Version 4.5.2** · [R1 release on GitHub](https://github.com/Vincenty64/Locktopus-Download/releases/latest) · [SHA-256 checksums](SHA256.txt)

- **Windows x64 (R1)** — install .NET Desktop Runtime 10 x64 if needed. Extract the entire ZIP archive into one folder and run the EXE from that folder. [Windows setup guide](Docs/Windows-4.5.2-EN.txt)
- **Android 11 or later (R1)** — open the APK on an arm64-v8a or x86_64 device. Select **README** in the app for instructions.

[New in Android R1 – three screenshot modes](#screenshots-on-android-r1)

**Back up your DAT file before updating.** Compare the package checksum with the value listed for that filename.

<!-- download-counts -->
**Downloads for this release** · Android APK **6** · Windows ZIP **2** · Dictionaries ZIP **1**

GitHub counts downloads of assets for this release. Updates are scheduled hourly and may be delayed.
<!-- download-counts -->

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

### Screenshots on Android R1

Go to **Settings → Privacy and clipboard → Screenshots**, choose a mode and save your changes.

- **Always block** — the default setting uses Android’s `FLAG_SECURE` to restrict screenshots and screen recording.
- **Allow for this session** — you can take screenshots until you lock the app, switch to another app or turn off the screen. Protection then resumes automatically.
- **Always allow** — permission stays active even after you restart the app. To restore protection, select **Always block** and save your changes.

**Both options that allow screenshots also allow recording visible passwords, codes and documents.** Use fictional data for demonstrations.

### How does Adi Shamir’s secret sharing scheme work?

> **You can create between 2 and 255 Shamir shares.** In Settings, you also choose the threshold, the minimum number of distinct shares required alongside your password to open the file. You can require anything from two shares to the entire set. With 10 shares, for example, you could choose 3 of 10, 7 of 10 or 10 of 10.

In this **two-of-three** example, Locktopus creates three share files. Any two can reconstruct the entire additional key. How is that possible? Each share contains a calculated value for **every byte of the key**. Combining two distinct results lets the app separate the key byte from the randomness introduced when creating the shares.

**A graphical example.** Imagine hiding the number **7**. Draw a straight line that crosses the vertical axis at 7. Choose its slope at random. Suppose it rises by 4 for each step to the right. The three shares correspond to points **A (1, 11)**, **B (2, 15)** and **C (3, 19)**.

![The solid line through A, B and C crosses the vertical axis at 7. The dashed line also passes through A but crosses the axis at 9.](Docs/Shamir.svg)

- **You have only A.** A line starting at 9 and rising by 2 also passes through (1, 11). The point alone cannot tell you whether the hidden number is 7, 9 or another value.
- **You have A and C.** The line rises by 8 over two steps, or 4 per step. Move one step back from A to the vertical axis and you get **11 − 4 = 7**. You can do this without B. Any other pair determines the same line.

#### When does a parabola come into play?

**In this three-of-five example**, each of the five shares corresponds to a point on a parabola. As with the straight line, the secret is the value where the curve crosses the vertical axis at *x = 0*.

![Both parabolas pass through A and E. The solid curve crosses the vertical axis at 20 and the dashed curve at 15. Only the solid curve passes through C.](Docs/Shamir-3-of-5.svg)

- **You have A and E.** Both parabolas pass through these points. One gives the secret **20**, the other **15**. These are just two of many possibilities.
- **You add C.** At *x = 3*, point C has a value of **2**. The dashed curve gives **6** there, ruling it out. Only one parabola passes through A, C and E. The secret is **20**. Any other three of the five shares give the same result.

**The threshold determines the maximum degree of the polynomial.** If unlocking requires *k* shares, the degree is at most *k − 1*. Both three-of-five and three-of-ten require three distinct shares from one set. The app draws fresh coefficients for each new set. Keep shares from different sets separate.

| Shares required | Maximum degree |
|---|---:|
| 2 of 3 | 1 (line) |
| 3 of 5 | 2 (parabola) |
| 4 of 7 | 3 |
| 5 of 10 | 4 |
| 100 of 255 | 99 |
| 255 of 255 | 254 |

Both graphs illustrate the principle using real numbers. Locktopus works with bytes in the finite field **GF(256)**.

<details>
<summary>How does Locktopus calculate the 64 bytes of the key?</summary>

Each of the 256 elements of **GF(256)** fits in one byte. Addition corresponds to XOR, and multiplication follows the rules of this field.

For a threshold of two, the app independently draws a random coefficient *a* for each key byte *s*. For share number *x*, it calculates `f(x) = s + a·x`. Each `.share` file includes the share number, set identifier, threshold and 64 calculated values. Given a single share, each of the 256 possible values of *s* fits the result for an equally likely choice of *a*.

When opening the file, the app uses **Lagrange interpolation** to calculate `f(0)` for each byte from the supplied shares. At zero, the term `a·x` disappears, leaving exactly *s*. This reconstructs all 64 bytes of the additional key. You still need the password to open the file.

For a three-of-five setup, the app draws two random coefficients per byte and uses `f(x) = s + a·x + b·x²`. Three distinct shares now determine the value at zero. Five is the total number of shares created.

</details>

**Using a password and shares to open a vault or password database**

Imagine someone copies your DAT file and learns your password. If you choose **Password and Shamir shares** when creating the file, the normal unlock process also requires a minimum number of `.share` files. You choose how many shares to create and how many must be presented together.

**How do you use a two-of-three setup?**

1. **Create the shares.** Select share protection, set the total to 3 and the threshold to 2. The app generates a random additional key independent of your password, splits that key into three shares and saves each in a separate file. Only the additional key is split.
2. **Store them separately.** Keep the first share on your laptop, the second on a USB drive you carry separately and the third on a spare drive in a safe place. Someone who steals only the laptop and gains access to its files has just one share.
3. **Open the file.** Select the DAT file, enter your password and add two distinct `.share` files from the same set. Use the first and second for everyday access. If you lose the USB drive, use the first and third. The app reconstructs the additional key and uses it together with your password to unlock the data.

**Sharing a family archive.** You could also give one share to each of three people. Opening the archive requires any two of their shares and the password. The app checks files, so anyone who keeps copies of two distinct shares and knows the password can open the archive alone later.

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

**Windows package verification.** In **Settings → System**, select the ZIP package check. Compare the result with the [checksum](SHA256.txt) for the entire downloaded archive. The EXE has a different checksum.

</details>

<details>
<summary><strong>Password management</strong> · Search, history, recycle bin and KDBX export</summary>

**Organising entries.** Use categories, tags, favourites and due dates. On Windows, press **Ctrl+F** and try `#home`, `login:anna` or `url:example.org` to narrow the results.

**History and recycle bin.** If you accidentally change a field, check the entry history. Deleted entries remain in the recycle bin until you empty it. Restoring earlier field values does not restore previous attachment contents.

**KDBX export.** To move data to KeePassXC or KeePassDX, export your database to KDBX. The export includes active entries, groups and custom fields. History, the recycle bin, Morph tags, favourites and due dates remain in the original DAT database. Review notes and custom fields before sharing the file.

</details>

<a id="security-whitepaper"></a>

## Security model, scope of protection and good practices

**Locktopus Morph X 4.5.2 R1 · Windows x64 and Android · 15 pages**

What should you do if you lose a phone, expose a MorphRecovery card or find conflicting DAT copies? This guide helps you assess what someone could have read and which credentials to change first.

It includes two ways to distribute Shamir shares, a recovery exercise without your main device and a review checklist. The guide explains the limits of protection in R1. It is not an independent security audit.

[**Download the English PDF**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Security-4.5.2-R1-EN.pdf) · [Pobierz PDF po polsku](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Security-4.5.2-R1-PL.pdf)

## Technical guide

**Release 4.5.2 R1 · Windows x64 and Android · 25 pages**

Anna creates a database on her laptop and opens it on her phone. How does the app check her DAT password without storing its text? Follow the process step by step to see how the salt, Argon2id and the master key work together. Learn how a password change differs from full key rotation and practise recovery with fictional data.

[**Download the English PDF**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.5.2-EN.pdf) · [Pobierz PDF po polsku](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.5.2-PL.pdf)

## Dictionaries

[**Download all six dictionaries (ZIP)**](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.5.2-R1-download/Locktopus-Slowniki.zip) · [Dictionary checksums](Slowniki/SHA256.txt)

Extract the archive and select the TXT file for your generator in the app. You can also **build your own dictionary** by copying an example, adding words or syllables and saving it as UTF-8. For MorphPhrase, preserve the category names and semicolons used in the sample, such as `kto;baker`.

- **MorphPhrase – stories** · [PL · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphPhrase-PL-500.txt) · [EN · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphPhrase-EN-500.txt)
- **MorphSyllable – syllables** · [PL · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphSyllable-PL-500.txt) · [EN · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphSyllable-EN-500.txt)
- **Passphrases** · [Phrase_pl.txt](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/Phrase_pl.txt) · [Phrase_en.txt](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/Phrase_en.txt)

## Author and licence

**Witold Parafiniuk** created Locktopus Morph X and retains the rights to the software. Private, non-commercial home use is free. Commercial, business or professional use requires the author’s permission. Third-party components remain subject to their own licences.
