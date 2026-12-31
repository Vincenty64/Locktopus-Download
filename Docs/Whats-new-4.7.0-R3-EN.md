# New in Locktopus Morph X 4.7.0 R3

[Home](../README.en.md) · [Polski](Nowosci-4.7.0-R3-PL.md)

Choose **Open read-only** to browse and copy data. The session also blocks changes to signature settings, biometrics and Windows Hello. The indicator on each tile shows the last known signature status.

## Opening a file in R3

First choose how to unlock your data. After regular sign-in, Locktopus checks the signature according to the policy for that file.

### I only need to read the data

If prompted for a private signing key, choose â€śOpen read-onlyâ€ť. You can search entries, copy data and verify the signature. To edit, lock the file, open it again and unlock the matching .msk key.

### What does the indicator mean?

Green means the last check confirmed a valid signature from a trusted key. Orange means you need to repeat the check or confirm the key. Grey means there is no result or an optional signature is missing. There is no indicator when checking is off.

### The indicator is red

Check whether the DAT and its signature came from the same save. Red can also mean a different key, a different archive or a missing required signature. Wait until sync finishes and verify again.

**The indicator shows the last known state. Green does not confirm that your copy is the latest or that the signing key is unlocked.**

## What read-only mode protects

A password or biometrics unlock your data. A public key verifies a signature. A private .msk key signs changes.

### What remains available?

You can read and copy data, check integrity and verify the signature. A read-only session still allows someone who has gained access to copy information.

### What does the application block?

You cannot modify entries, documents, signature settings or biometric and Windows Hello bindings in this session. You cannot sign the original file again. A database inside a read-only vault inherits the restriction.

### If the private signing key is missing

If a signature is required, reading still requires successful verification. If you enabled MorphRecovery earlier, choose recovery at sign-in and use the cards with the DAT. Save the recovered data separately.

**Keep the original DAT and its signature. Recovery cards cannot restore a private .msk key. Check the contents before signing a recovered copy.**

## Signing settings

**MorphSignature** can bind a trusted key to a vault or database and sign changes automatically. You can also leave checking off. If a signature cannot be confirmed, previously activated MorphRecovery cards let you recover the data into a separate file.

In **Settings → Digital signatures**, create and name a signing key. Keep the private .msk safe. Share only the public .pub. Check the full fingerprint with the owner through another channel. In the key list you can rename keys, review bindings and remove trust. Opening the private key again does not restore trust.

Automatic backup signing is a separate setting. Check the protection panel and the local log for verification results.

## Checking signatures on open

Open a database or vault and select Security → MorphSignature. Each file has its own policy. For a database inside a vault, configure the parent vault.

###  Choose a policy

Checking is off by default. Check if present allows unsigned files and warns about mismatches. Require signature blocks normal opening unless the signature is valid and the key is trusted. Sign the current DAT before enabling this option.

###  Choose an expected signer

If one person signs the file, select their key. Other trusted signers will no longer satisfy this rule. Use descriptive names to tell keys apart and compare full SHA-256 fingerprints to establish identity. The policy applies on this device at this location.

###  Save the signature with your changes

Required mode signs changes on save. In other modes you can enable this separately. Unlock the matching .msk before editing. For Android cloud storage, grant folder access so the app can write the .sig next to the DAT.

Move name.dat and name.dat.sig together. Set up the policy separately on the second device. Sync services may deliver the two files at different times.

## Missing signatures and keys

A missing signature, a lost signing key and a lost DAT password need different responses. Preserve a copy of the files you still have before you begin.

###  The .sig file is missing

Wait for synchronization to finish. Look for the signature that belongs to this exact version of the DAT. If stored elsewhere, select it manually. If verification fails, confirm where the file came from before proceeding.

###  The private .msk is missing

Existing signatures can still be checked with the public key. Signing a new version requires a private key. Once you regain access, establish a new signing key and send the new fingerprint to recipients over an independent channel.

###  Recover into a separate file

If you previously activated MorphRecovery, select recovery and provide the card or required set of shares. With signature checking enabled, save the recovered data under a new name. Preserve the original and inspect the copy before assigning a new key.

Cards require the DAT. They restore access to data. They cannot establish who signed the file, prove it is current or restore the private signing key.
