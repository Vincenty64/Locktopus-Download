# Check your download (optional)

**You only need the ZIP for Windows or the APK for Android to install Locktopus.** The extra files are for verification. You can skip these steps. If you choose to check, do so before extracting the ZIP or installing the APK.

## 1. Does the download match the published file?

1. Open [SHA256.txt](../SHA256.txt) for the same release. Find the line with the exact file name you downloaded.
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

## 2. Did the publisher sign the checksum list?

If you already have a trusted copy of Locktopus with MorphSignature, you can also verify the list itself.

1. Download **SHA256.txt** and **SHA256.sig** from the same [release](https://github.com/Vincenty64/Locktopus-Download/releases/latest).
2. Open **Settings → Digital signatures → MorphSignature → Verify release**.
3. Select **SHA256.txt** first, then **SHA256.sig**.
4. A valid result confirms the signature on the list. Check the actual ZIP or APK as described in step 1 as well. If the signature is invalid or verification fails, stop and confirm the source before installing.

**What is [Locktopus-PublicKey.txt](../Locktopus-PublicKey.txt) for?** It contains the publisher’s public key for independent verification. Locktopus already knows its fingerprint. You do not need to download or import this key, create a personal signing key or open a vault.

<details>
<summary>Publisher key fingerprint for independent verification</summary>

Confirm this fingerprint through a separate trusted channel. It is the SHA-256 digest of the Base64-decoded public key, not the checksum of the text file or the application.

`1C62972B1A8C354469312A3BFD18F3AB33CC2E9F7369FFBAFE592074054CA05A`

</details>

[Back to downloads](../README.en.md#download)
