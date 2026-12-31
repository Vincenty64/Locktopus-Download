# MorphSignature step by step

[Home](../README.en.md) · [Polski](MorphSignature-PL.md) · Locktopus Morph X 4.7.0 R4

**Do you need a signature?** If you just want to store encrypted data, you can leave **No check** selected. Signatures are especially useful when moving a vault between devices, receiving a backup from another person or checking whether a cloud copy is identical to the file that was signed.

**Example.** You edit `Home.dat` on your computer and only want to read documents and passwords on your phone. Create a key and sign the vault on the computer. Transfer three files to your phone — `Home.dat`, `Home.dat.sig` and `Home.pub`. The private key `Home.msk` can stay on the computer. You still need your usual credentials to unlock the data on your phone.

## Choose a task

- [Sign my first vault or database](#start) · [Verify a file I received](#verify)
- [Check signatures every time I open a file](#policy) · [Understand the colours](#status)
- [Work on two devices](#sync) · [Sign backups](#backup)
- [Change keys or remove trust](#trust) · [Troubleshoot opening a file](#help)
- [Verify a downloaded application release](#release)

## 1. Which file is which?

| Example file | Purpose | How to store it |
|---|---|---|
| `Home.dat` | An encrypted vault or standalone password database. | Keep it with its matching signature and maintain independent backups. |
| `Home.dat.sig` | A detached signature for one exact version of the DAT. Includes the public key. | Transfer it with the matching DAT. A change to the contents requires a new signature. |
| `Home.msk` | The password-protected private key used to sign files. | Keep a secure backup. Never send the key or its password to a recipient. |
| `Home.pub` | The public key a recipient can add to their trusted keys. | You can share it. Confirm the full SHA-256 fingerprint separately. |

**Three distinct tasks.** Your password and any required access key file or Shamir shares unlock the data. A signature lets you check whether the signed contents have changed. Trust means you recognise the signing key. The password for the `.msk` file cannot replace the vault password.

> A validly signed copy may still be older than the one you need. Check the data revision too. A signature does not establish that a document in the vault is safe to run.

## 2. Where are the controls?

- **Configuration → Digital signatures → MorphSignature**. Create or open a key, export the public key, manage trust, sign a selected file or check a DAT and SIG pair. You do not need to unlock a vault just to verify the pair.
- **Open vault or database → Security → MorphSignature**. Decide how this specific file should be checked and signed when opened or saved. On Android expand the vault or database options first. Tap MorphSignature directly to avoid running the separate operation selected above it.

For a database inside a vault, return to the parent vault and configure the policy there. The signature covers the entire outer DAT, including embedded databases. Editing an entry and saving the vault changes the signed contents.

<a id="start"></a>

## 3. Your first signature on a computer or phone

### A. Create your signing key

1. Practise on a test copy. Finish saving and close the file so that its contents stay the same during signing.
2. Open MorphSignature in Configuration and choose **Create key**. Give the key a recognisable name such as “Home – Witold’s computer”. The name in the list can differ from the filename.
3. Choose an algorithm. **ML-DSA-44** produces smaller signatures than **SLH-DSA-SHA2-128s**. You can also choose both together. The resulting signature has two parts and both must verify. If you have no specific requirements, you can leave the first option selected.
4. Enter and repeat a separate password for the key. Use **Show password** if needed. Save the file as, for example, `Home.msk`. Make a secure backup and ensure you can retrieve the password.
5. Choose **Open .msk**, select the saved file and enter its password. Check the active key name and fingerprint. Creating a key file alone does not mean that this key is active for signing.
6. Export the public key. Choose **Export .pub** on Windows or **Export public key** on Android. Save it as, for example, `Home.pub`. Open **Details** to see the full fingerprint.

### B. Sign the saved file

1. In the same window choose **Sign DAT** and select `Home.dat`. Check the location carefully if you keep files with the same name in different cloud folders.
2. Save the signature in the same folder as `Home.dat.sig`. Keep the `.dat` part before `.sig`. If an older signature is already there, preserve the older pair in a separate folder first.
3. Check both files as described below. Then choose **Lock key** if you are done signing.
4. If you want the application to check this file automatically, configure a [DAT policy](#policy). Manually signing a file does not enable checks on open.

<a id="verify"></a>

## 4. Checking a signature and identifying the sender

**If you only have the DAT and SIG**, you can check that they match immediately. To establish who signed the file, compare the fingerprint with a reliable reference. A public key arriving with the document does not establish its origin.

1. Open MorphSignature in Configuration. Choose **Verify DAT signature** on Windows or **Check DAT** on Android.
2. Select `Home.dat` first, then its corresponding `Home.dat.sig`. Do not select a `.pub` or `.msk` file in the second step.
3. Stop if the signature is invalid. Check that the versions match. Trusting a key cannot repair a mismatched signature.
4. If the signature is valid but the key is unknown, ask its owner to open their key **Details**. Compare all 64 characters of the SHA-256 fingerprint, for example by calling a number you already know. For your own devices, compare the screens side by side.
5. To remember a verified key, choose **Add trusted .pub key** on Windows or **Trust .pub key** on Android. Select `Home.pub`, confirm the fingerprint and give it a name. If **Trust key** appears when opening a DAT, you can use the key from the signature after the same fingerprint check.
6. Verify again. Check both the signature result and the name of the trusted key. **Copy fingerprint** helps you compare the value. Copying it does not grant trust.

<a id="policy"></a>

## 5. How to set a policy for one vault or database

Open the DAT for editing and select **Security → MorphSignature**. If you see only a summary, verification and a close button, you are in read-only mode. Lock the file and reopen it for editing.

| Setting | What happens when opening the file? | When to use it |
|---|---|---|
| **No check** | No automatic signature check. Manual verification remains available. | You do not use signatures or only check selected copies. |
| **Check if present** | A missing signature does not block access. A problem with an available signature triggers a warning. | You are testing the setup or sometimes receive unsigned files. |
| **Require signature** | Regular opening requires a valid signature from a trusted key matching the policy. Each save requires signing. | You have verified the DAT and SIG pair and know how changes will be signed. |

### Example of setting up required signatures

1. Keep a backup of the DAT and SIG pair. Verify it and make sure you can open the private key on the device where you intend to edit.
2. Select **Require signature**. Under **Expected signer** choose a specific key such as “Home – Witold’s computer”. **Any trusted key** also accepts other keys on your local trust list. Only use it when that is intentional.
3. Select **Verify signature**. For the first signature on your own known file, you can use **Sign now** with the correct key unlocked. This writes the signature immediately and may replace the existing SIG. Never use it to silence warnings about an unfamiliar copy.
4. **Sign on save** is mandatory in required mode. In other modes it is a separate choice. If you change a DAT without signing it again, the old SIG no longer matches. **Sign automatic backups** applies to separate backup files.
5. Choose **Save settings** to remember the policy. The application verifies the signature before accepting required mode. If verification fails, check the files and the selected key.
6. Lock the vault or database and reopen it. Authenticate to the data first. After checking the signature, the application may ask whether to unlock the signing key for editing.

> The policy is tied to the device, location and archive identity. Review the settings when linking a copy in a new location. Copying DAT and SIG files does not transfer your trusted key list.

## 6. What to choose when opening a file

- **Unlock key and edit** — select the correct `.msk` and enter its password. Use this when changes or backups need signing and the matching key is not active.
- **Open read-only** — browse, search, copy and verify data without the private signing key. Normal credentials and signature policy still apply. You cannot edit entries, documents, signature policy, biometric bindings or Windows Hello in this session. Embedded databases inherit the restriction.
- **Open once despite warning** — may appear under optional checking. You are choosing to proceed with unconfirmed data. This neither grants trust nor guarantees read-only access. Cancel if unsure.

<a id="status"></a>

## 7. Indicators on the right of each tile

| Indicator | Meaning and next step |
|---|---|
| None | Checking is off. Review the policy in Security if you expected a check. |
| ⚪ Grey | No result yet or an optional signature is missing. Check the SIG location. |
| 🟠 Orange | Recheck the file, confirm a key or resolve an access issue. Read the message and retry. |
| 🔴 Red | Invalid signature, wrong key, different archive or missing required signature. Preserve the files and check their origin. |
| 🟢 Green | The last check confirmed a signature from a trusted key matching the policy. |

**How to get a green result.** Confirm that both files are available, verify the fingerprint and trust, enable checking for the correct location, save the policy and reopen the file. If needed, use **Verify signature** in the DAT security settings. The indicator uses the last result and available file information. It does not mean the private key is unlocked. See the protection status and local log for details.

<a id="sync"></a>

## 8. Edit on the computer and read on the phone

1. **Windows.** Sign `Home.dat`. Set the expected key and enable signing on save. On a test copy, edit an entry, save and verify the new pair.
2. **Sync.** Include both `Home.dat` and `Home.dat.sig`. A filter limited to `*.dat` will skip the signature. Wait for both transfers to finish. Avoid editing two copies at once.
3. **Android.** Import `Home.pub` as trusted after checking its fingerprint against the computer. Verify the pair manually. If your provider grants access to a single document, the adjacent SIG may be invisible. Use **Select signature** or grant access to the relevant folder if supported.
4. **First setup on the phone.** Configure this location in an editable session. If the link is already read-only, you can verify the pair manually in Configuration. Do not assume the Windows policy is active on the phone.
5. **Later openings.** If prompted for a signing key, choose read-only. You do not need to copy the private key to the phone for reading. Sync a new pair after each update. Keep the public key until the signing key changes.

<a id="backup"></a>

## 9. Two settings for signing backups

- **Sign automatic backups** in the DAT security settings remembers the choice for that archive. The matching trusted key is required. If you specified an expected signer, the active key must match.
- **Sign automatic backups this session** in Configuration lets you use the current key for backups without their own backup signing rule. The individual DAT backup setting takes priority. Check which key is active first.

After a backup, locate its own SIG and verify it against the backup. Do not assume the original signature matches another file. Copying files in a file manager does not trigger Locktopus signing.

<a id="trust"></a>

## 10. Changing keys and removing trust

**Rename** makes a key easier to find. Its fingerprint stays the same. When names look similar, open **Details** and check the fingerprint and associated archives.

**Lock key** stops using the key for signing in the current session. The saved `.msk` stays on disk. You can reopen it with its password.

**Remove trust** in the selected key’s details removes local trust. Existing signatures can still be checked, but the key no longer meets the trust requirement. Policies referencing it remain active. Reopening the `.msk` does not restore trust. Review trust separately on every other device.

### Planned key replacement

1. Preserve the previous DAT and SIG pair with the public key for future verification. Verify the old pair before proceeding.
2. Create and back up the new key. Give recipients the new `.pub` and confirm the new fingerprint through an independent channel.
3. On the editing device open the verified original under its old policy. Open key management in Security and unlock the new key. Select it as the expected signer. Use **Sign now**, then **Verify signature** and **Save settings**.
4. Reopen to check the result. Prepare other devices that expect the old key before syncing. Alternatively, link the new pair in a separate location, verify it and set its new policy. Review all dependencies before retiring the old key.

If you suspect key compromise, stop signing and syncing, notify recipients and remove trust on your devices. Re-sign only a copy whose origin you have independently confirmed.

<a id="help"></a>

## 11. Troubleshooting

| Symptom | What to do |
|---|---|
| Signature missing after sync. | Look for the full DAT filename with `.sig` appended. Select the signature manually. Choose **Retry** when syncing finishes. |
| Signature mismatch. | Do not overwrite it. Preserve both files, check their revisions and obtain a matching pair from a trusted source. |
| A trusted key is rejected. | Compare the expected fingerprint with the actual signer. Check whether a different archive was saved under the same name. |
| The app asks for a key despite a valid signature. | Check signing on save and backup settings. Green confirms verification. Signing also requires the private key. |
| Private key or its password missing. | If verification succeeds, choose read-only. A public key cannot sign changes. For editing, restore your key backup or recover a separate data copy and create a new key. |

### Recovering data to a separate DAT

1. Keep the original and any available signature. If you cannot establish where the copy came from, look for a known good version first.
2. If you have the primary credentials, use them to sign in. On a signature problem look for **Recover a copy** on Windows or **Recover a copy using credentials** on Android. If you used quick unlock, retry with your password and all required access factors.
3. If **MorphRecovery** was enabled earlier, you can instead select recovery at sign-in and use the DAT with the card or required set of cards. You do not need the signing key. Without prior card setup this route is unavailable.
4. After verification, set new credentials and save the recovered DAT under a new name. Review the contents before assigning a new signature. Preserve the original until the review is complete.

> Recovery restores access to data. It cannot restore a lost signing key, confirm authorship or establish whether a copy is current.

<a id="release"></a>

## 12. Application release signatures

Use **Verify release** to check the publisher’s checksum list. Select `SHA256.txt` followed by `SHA256.sig` from the same release. Then compare the SHA-256 of your APK or ZIP with the row for that exact filename. You do not need a personal signing key or to add the publisher to your trusted vault signers.

[Step-by-step package verification](Verify-download-EN.md) · [Back to home](../README.en.md)
