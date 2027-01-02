# Licences and software bill of materials for 4.7.0 R7

[Home](../README.en.md) · [Polski](SBOM-PL.md)

## Reading a licence in the app

1. On Windows, extract the complete ZIP, keeping the documents and the **licenses** directory together. On Android, install the APK, which includes the licences.
2. Open **Readme** and select **Third-party component licences** at the bottom.
3. Expand a library to see its purpose and original licence text. You can do this offline without opening a vault.

Both apps use BouncyCastle.Cryptography, KeePassXC.Kdbx and ZXing.Net. Windows also includes notices for libsodium and Rust. Android now includes .NET Mono, .NET for Android and System.IO.Hashing notices and an updated BouncyCastle notice.

## Verification files

- [Component inventory and licences (Polish PDF)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/Locktopus-SBOM.pdf) covers scope, dependencies and asset provenance. The first page lists SHA-256 hashes for the two packages.
- [Windows (JSON)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/SBOM-Windows.json) and [Android (JSON)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/SBOM-Android.json) are CycloneDX 1.6 inventories. The **metadata.component** field identifies the package. The **components** and **dependencies** arrays describe the files, libraries and relationships.
- [Licences and notices (TXT)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/THIRD-PARTY-NOTICES.txt) contains the original terms for both platforms.
- [SHA-256 checksums](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/SHA256.txt) and the [manifest signature](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/SHA256.sig) cover both apps, the four documents above and both texts of licence 1.1. [How to verify downloads](Verify-download-EN.md).

## Asset provenance

All graphics and dictionaries were created by AI as part of the Locktopus Morph X project. See page 4 of the PDF.

The inventory does not certify the absence of vulnerabilities. The separate optional dictionary download is outside the scope of this inventory.

[Locktopus terms of use](Licence-EN.md)
