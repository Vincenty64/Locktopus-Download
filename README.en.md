![Locktopus Morph X — Personal Cryptographic Data Protection System](Docs/Locktopus.svg)

[Polski](README.md) · **English**　 |　 [Download](#download) · [Generator](#password-generator-and-morphtrainer) · [Security](#data-protection) · [More features](#advanced-features) · [Technical guide](#technical-guide) · [Dictionaries](#dictionaries)

**Locktopus Morph X** combines an encrypted document vault with a password manager for Windows and Android. You choose where to store your DAT file, how to unlock it and where to keep your backup.

You can start with a standalone password database. To keep scanned documents and account details in one file, place the database inside a vault and give it a separate password.

## Download

**Version 4.5.2** · [GitHub release](https://github.com/Vincenty64/Locktopus-Download/releases/latest) · [SHA-256 checksums](SHA256.txt)

| Platform | Package | Getting started |
|---|---|---|
| Windows x64 | [**Download ZIP**](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.5.2-download/Locktopus-Morph-X-4.5.2-R1-Windows-x64.zip) | Install .NET Desktop Runtime 10 x64. Extract the entire folder and run the EXE. |
| Android 11 or later | [**Download APK**](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.5.2-download/Locktopus-Morph-X-4.5.2-Android.apk) | Open the APK on an arm64-v8a or x86_64 device. |

Back up your DAT file before updating. Compare the package checksum with the value listed for that filename. Read the [Windows 4.5.2 guide](Docs/Windows-4.5.2-EN.txt) for setup instructions. On Android, select **README** in the app.

<!-- download-counts -->
**Downloads for this release** · Android APK **0** · Windows ZIP **0** · Dictionaries ZIP **0**

GitHub counts downloads of release assets. Figures refresh hourly.
<!-- download-counts -->

## What can you do with Locktopus?

| Feature | Example |
|---|---|
| 🔒 **Vault** | Store scanned contracts, photos and other documents in an encrypted file. |
| 🔑 **Password database** | Organise accounts into groups, add URLs, custom fields and attachments, and review earlier field values in the entry history. |
| 🎲 **Generators** | Generate passwords and passphrases, combine syllables with MorphSyllable or create short stories with MorphPhrase. |
| ⏱ **TOTP codes** | Generate time-based login codes. Storing the TOTP secret alongside the password gives anyone with access to the unlocked database both factors. |
| 📂 **KDBX import** | Import entries from KeePassXC or KeePassDX. Keep the original until you have checked the entries and attachments. |

## Password generator and MorphTrainer

For a password you usually paste into a sign-in form, generate a random string of **16 to 64 characters**. If you often type it by hand, try a passphrase of **4 to 50 words**. Both modes use a cryptographic random number generator.

**MorphSyllable** combines syllables into pronounceable words. **MorphPhrase** builds short stories. Choose a language and style, set the sentence and word counts, select a separator and optionally add digits or a special character. The estimate in bits reflects how the generator selected the result and helps you compare settings.

**MorphTrainer** helps you memorise a password. Review the full password, practise recalling it in sections and then type it from memory. Preserve capitalisation and actual spaces, but leave out any extra spacing the trainer uses to make the text easier to read.

## How an embedded database works

![Two layers of protection. One password opens Home.dat and its documents. A second password unlocks the database inside.](Docs/Vault-EN.svg)

Opening **Home.dat** gives you access to your documents. The embedded database stays locked until you unlock it separately. Adding an existing database to the vault creates a copy. Editing that copy updates the vault file and leaves the original database unchanged.

**Working across devices.** Transfer the current DAT file to the second device and make sure you have access to any required keys. Installing the app alone does not transfer your data. Check that you have the latest copy before editing.

## Data protection

### Calibrating Argon2id on your device

In **Settings**, run a timing test with sample data. Locktopus uses the measured time and your target duration to suggest a number of Argon2id passes. You decide whether to apply the result. If you use both a computer and a phone, test your settings on the less powerful device too. Changing the profile in Settings leaves existing files unchanged.

### File and session protection

- **Database access.** Argon2id processes your password with a random salt. Depending on the protection profile, you can also require a key file or a minimum number of shares. HKDF derives separate keys for different tasks.
- **Encryption and integrity.** XChaCha20-Poly1305 encrypts the contents and detects changes to protected data. Full verification also checks a BLAKE2b hash tree.
- **Morph Memory Shield.** Locktopus protects session keys and keeps selected fields, including usernames, passwords and notes, encrypted in memory. Displaying, editing or copying a value requires briefly decrypting it. Passwords on the clipboard and exported documents need separate protection.
- **Screen capture protection.** On Android, the app uses `FLAG_SECURE`. On Windows, you can enable window protection. These features help keep sensitive information out of screenshots and screen recordings. Their effectiveness depends on the operating system and the capture tool.

### Event log

Enable logging to see when an entry was added, edited or moved to the recycle bin. The encrypted local log retains up to **250 recent events**. It may include filenames, file locations, entry titles and the names of changed fields. Keep passwords and other secrets out of these names and titles.

### MorphRecovery — recovering access

Open the security settings of an unlocked vault or database and select **MorphRecovery**. Save the cards as a PDF or print them, complete activation and test recovery without changing your password. Choose a Standard card or a set of cards using Shamir’s secret sharing. With a two-of-three threshold, any two distinct cards from the same set suffice. Prepare separate sets for the vault and the embedded database.

> [!IMPORTANT]
> Make a fresh DAT backup after activating recovery. Cards can restore access to a file you still have. They cannot recreate lost documents. There is no central password reset.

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

## Technical guide

**Release 4.5.2 · Windows x64 R1 and Android · 12 pages**

How does Locktopus store an account password, and how does that differ from the password you use to unlock the database? Follow an entry from the form into a DAT file, then try the backup and recovery exercise with fictional data.

[**Download the English PDF**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.5.2-EN.pdf) · [Pobierz PDF po polsku](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.5.2-PL.pdf)

## Dictionaries

[**Download all six dictionaries (ZIP)**](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.5.2-download/Locktopus-Slowniki.zip) · [Dictionary checksums](Slowniki/SHA256.txt)

Extract the archive and select the TXT file for your generator in the app. You can also **build your own dictionary** by copying an example, adding words or syllables and saving it as UTF-8. For MorphPhrase, preserve the category names and semicolons used in the sample, such as `kto;baker`.

| Generator | Polish | English |
|---|---|---|
| MorphPhrase – stories | [PL · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphPhrase-PL-500.txt) | [EN · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphPhrase-EN-500.txt) |
| MorphSyllable – syllables | [PL · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphSyllable-PL-500.txt) | [EN · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphSyllable-EN-500.txt) |
| Passphrases | [Phrase_pl.txt](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/Phrase_pl.txt) | [Phrase_en.txt](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/Phrase_en.txt) |

## Author and licence

**Witold Parafiniuk** created Locktopus Morph X and retains the rights to the software. Private, non-commercial home use is free. Commercial, business or professional use requires the author’s permission. Third-party components remain subject to their own licences.
