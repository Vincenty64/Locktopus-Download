![Locktopus Morph X — Personal Cryptographic Data Protection System](Docs/Locktopus.svg)

<!-- download-counts -->
**Downloads for this release** · Android APK **1** · Windows ZIP **1** · Dictionaries ZIP **0**

GitHub counts downloads of assets for this release. The download counter refreshes about once an hour.
<!-- download-counts -->

🇵🇱 [Polski](README.md) · 🇬🇧 **English**

[**Download**](#download) · [Video](#locktopus-in-4-minutes) · [Digital signatures](#morphsignature--digital-signatures) · [Security](#data-protection) · [Features](#key-features) · [Security PDF](#security-model-scope-of-protection-and-good-practices) · [Technical guide](#technical-guide) · [Dictionaries](#dictionaries)

[SBOM](Docs/SBOM-EN.md) · [Licences](Docs/Licence-EN.md) · [Verify release authenticity](Docs/Verify-download-EN.md) · [**Report a vulnerability**](SECURITY.md#report-a-vulnerability-privately) · [Changelog](CHANGELOG.md#changelog)

**Locktopus Morph X** combines an encrypted document vault with a password manager for Windows and Android. You choose where to store your DAT file, how to unlock it and where to keep your backup.

**Locktopus works without an internet connection.** [Offline use](#privacy-and-offline-use)

## New in 4.7.0 R7

**R7 introduces licence 1.1.** When you upgrade from R6, the app asks you to accept the revised terms. Sections 7 and 8 explain the risk of data loss, how to keep backups, and the scope and exceptions of the author’s liability limitation.

Before updating, keep an independent copy of your DAT file and check that you can open it. A software error or file corruption may prevent access even if you have the correct password and all required keys.

[Licence 1.1](Docs/Licence-EN.md) · [Licence 1.0 for R6](https://github.com/Vincenty64/Locktopus-Download/blob/v4.7.0-R6-download/Docs/Licence-EN.md)

## Locktopus in 4 minutes

See how to create a vault, add documents and store a password database inside it. The video also covers the password generator, Shamir’s secret sharing, access recovery and digital signature verification.

[<img src="Docs/Locktopus-Morph-X-PL.jpg" alt="Locktopus in 4 minutes" width="480">](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/Locktopus-Morph-X-PL.mp4)

[**Download the video in Polish**](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/Locktopus-Morph-X-PL.mp4) · MP4 · Full HD · 04:00 · 22 MB

## Download

[![Download Locktopus (Windows x64 · ZIP)](Docs/Windows-EN.svg)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/Locktopus-Morph-X-4.7.0-R7-Windows-x64.zip) [![Download Locktopus (Android 11+ · APK)](Docs/Android-EN.svg)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/Locktopus-Morph-X-4.7.0-R7-Android.apk)

**Version 4.7.0** · [R7 release on GitHub](https://github.com/Vincenty64/Locktopus-Download/releases/latest)

Windows x64 requires .NET Desktop Runtime 10. Android requires version 11 or later. Back up your DAT files before updating.

> **Windows** — The Windows application is currently distributed without a Microsoft Authenticode signature. Before running it, we recommend [checking the ZIP file’s SHA-256 checksum and verifying the digital signature on the release manifest](Docs/Verify-download-EN.md).

[Installation and update instructions](Docs/Installation-EN.md) · [Package verification](Docs/Verify-download-EN.md)

## Key features

Store documents in a vault and organise accounts, attachments and one-time codes in a password database. You choose where to save your files.

[Explore vaults and password databases](Docs/Features-EN.md)

## Privacy and offline use

Locktopus works offline. Learn when opening a website or using a cloud folder involves another application or service.

[See how offline access works](Docs/Privacy-EN.md)

## Data protection

Choose how to unlock your data and prepare a recovery plan. Store recovery cards separately from your DAT file.

[Set up access, automatic locking and recovery](Docs/Protection-EN.md)

## MorphSignature – digital signatures

How can you tell whether the vault on your phone is the exact file you signed on your computer? MorphSignature checks the DAT against its signature and identifies trusted signing keys. Verify files manually or whenever you open a vault or database.

[**Step-by-step guide to keys, signing, status indicators and recovery**](Docs/MorphSignature-EN.md)

## How an embedded database works

Keep a password database alongside related documents inside a vault. Open the vault first, then unlock the database with its own credentials.

[Work with a database inside a vault](Docs/Embedded-database-EN.md)

## Password generator and MorphTrainer

Generate a random password, a short story or a sequence of syllables. Use MorphTrainer to practise recalling it.

[Choose a generator and practise recall](Docs/Generator-EN.md)

## Advanced features

Adjust protection profiles, size masking and session settings. Manage backups and entry history. Exchange data with applications that support the KDBX format.

[Explore advanced settings](Docs/Advanced-EN.md)

## Security model, scope of protection and good practices

This 18-page guide explains how to respond to a lost phone, exposed recovery card or conflicting copies of a DAT file.

[**Download the English PDF**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Security-4.7.0-R7-EN.pdf) · [Pobierz PDF po polsku](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Security-4.7.0-R7-PL.pdf)

## Technical guide

Follow a database from creation on a laptop to unlocking on a phone. The 28-page guide explains Argon2id, encryption and digital signatures.

[**Download the English PDF**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.7.0-EN.pdf) · [Pobierz PDF po polsku](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.7.0-PL.pdf)

## Dictionaries

[**Download all six dictionaries (ZIP)**](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/Locktopus-Slowniki.zip) · [Dictionary checksums](Slowniki/SHA256.txt)

Use six Polish and English word lists for phrases, stories and syllables, or use them as templates for your own lists.

[Dictionary formats and individual files](Docs/Dictionaries-EN.md)

## Licences and software bill of materials

The SBOM lists components and dependencies for this release. You only need the ZIP or APK to install the application.

[**SBOM · PDF (PL)**](Locktopus-SBOM.pdf) · [Guide and downloads](Docs/SBOM-EN.md)

## Author and licence

**Witold Parafiniuk** owns the rights to Locktopus. Private, non-commercial home use is free. Business or professional use requires permission. The software has not yet undergone an independent security audit.

[Licence and source code access](Docs/Licence-EN.md)
