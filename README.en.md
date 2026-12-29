![Locktopus Morph X — Personal Cryptographic Data Protection System](Docs/Locktopus.svg)

[Polski](README.md) · **English**　 |　 [Download](#download) · [Generator](#password-generator-and-morphtrainer) · [Security](#data-protection) · [Technical guide](#technical-guide) · [Dictionaries](#dictionaries)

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
