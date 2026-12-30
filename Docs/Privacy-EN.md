# Privacy and offline use

Locktopus encrypts and decrypts data on your device. With your DAT file and any required keys available locally, you can open your vault, edit your password database, generate passwords and TOTP codes, and create local backups while offline.

### Opening a website from an entry

Saving a URL or viewing a password entry does not connect to the website. To visit the site, select **Open** next to the address on Windows or **Open website** on Android.

Locktopus passes the **full URL** to the operating system. Windows opens it in your default browser. Android opens it in a browser or an app associated with the link. That browser or app handles the connection to the website.

Locktopus does not add your username, password, TOTP code or notes from other fields to the URL or automatically fill in the sign-in form. If the URL itself contains sensitive information such as a one-time sign-in token, the app opening the link receives it as part of the address.

This feature supports `https://` and `http://` addresses. For unencrypted HTTP links, Locktopus displays a warning and asks for confirmation. Before entering your password, check the domain name and make sure the site uses HTTPS.

[Back to overview](../README.en.md)
