# How an embedded database works

You can start with a standalone password database. To keep scanned documents and account details in one file, place the database inside a vault and give it a separate password.

![Two layers of protection. One password opens Home.dat and its documents. A second password unlocks the database inside.](Vault-EN.svg)

Opening **Home.dat** gives you access to your documents. The embedded database stays locked until you unlock it separately. Adding an existing database to the vault creates a copy. Editing that copy updates the vault file and leaves the original database unchanged.

**Working across devices.** Transfer the current DAT file to the second device and make sure you have access to any required keys. Installing the app alone does not transfer your data. Check that you have the latest copy before editing.

[Back to overview](../README.en.md)
