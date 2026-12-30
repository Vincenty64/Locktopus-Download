# Data protection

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

[How secret sharing works, with examples, graphs and setup instructions](Shamir-EN.md)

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

[Back to overview](../README.en.md)
