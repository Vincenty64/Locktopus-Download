# Advanced features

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

</details>

<details>
<summary><strong>Password management</strong> · Search, history, recycle bin and KDBX export</summary>

**Organising entries.** Use categories, tags, favourites and due dates. On Windows, press **Ctrl+F** and try `#home`, `login:anna` or `url:example.org` to narrow the results.

**History and recycle bin.** If you accidentally change a field, check the entry history. Deleted entries remain in the recycle bin until you empty it. Restoring earlier field values does not restore previous attachment contents.

**KDBX export.** To transfer data to other applications that support the KDBX format, export your database in that format. The export includes active entries, groups and custom fields. History, the recycle bin, Morph tags, favourites and due dates remain in the original DAT database. Review notes and custom fields before sharing the file.

</details>

<a id="security-whitepaper"></a>

[Back to overview](../README.en.md)
