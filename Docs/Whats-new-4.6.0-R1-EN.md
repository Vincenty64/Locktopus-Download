# What’s new in Locktopus Morph X 4.6.0 R1

[Back to the home page](../README.en.md) · [Polski](Nowosci-4.6.0-R1-PL.md)

## MorphSignature on Windows and Android

When you share a vault, password database or backup, you can include a digital signature. The recipient can check whether the DAT file has changed since you signed it. They can do this without your vault password or private key.

### Sign a file

1. Open **Settings → Digital signatures → MorphSignature**.
2. The first time, choose **Create key**. Select ML-DSA-44, SLH-DSA-SHA2-128s or both. Dual mode requires both signatures to verify successfully.
3. Set a separate password for the key. **Show password** reveals both fields so you can check what you typed. Save the `.msk` file and select **Open .msk**. **Keep this file and its password private.**
4. Save changes to the vault or database. Choose **Sign DAT** and select the saved file. Keep the signature alongside it, for example `budget.dat` and `budget.dat.sig`.
5. Send both files to the recipient. The first time you share a file, also export your public `.pub` key so the recipient can confirm who signed it.

Sign the DAT again after editing. To sign automatic backups, enable the option after opening the key. It stays active until the next lock.

### Verify signatures and manage trust

- **First contact.** Choose **Trust .pub key**. Before confirming, compare the entire SHA-256 fingerprint with the sender through another known channel, such as a phone call.
- **Check a file.** Choose **Check DAT**, select the DAT file, then its `.sig` signature. You can also enable checks when opening a DAT. If Android grants access to a single file, select both files manually.
- **Read the result.** For a valid signature from an unknown key, confirm the sender’s identity. If the signature is invalid, check that the files belong to the same saved version. Even a valid signature can belong to an older copy.
- **Remove trust.** On Windows, select the fingerprint and click **Remove trust**. On Android, the button appears below the fingerprint. This change applies only to the current device.

To check the downloaded application, follow the [ZIP and APK verification guide](Verify-download-EN.md). You do not need to create your own key for this.

## Warnings when saving an entry

When you add or change a password or TOTP secret, Locktopus checks for the same value in other active entries in that database. The TOTP secret is the persistent key used to generate one-time codes. If you see a warning, you can return to editing or save anyway. Editing only a note skips the check.

## Library updates

Both applications use KeePassXC.Kdbx 0.5.3 for KDBX databases. Windows also uses libsodium 1.0.23. Signatures are optional and leave the DAT format unchanged.
