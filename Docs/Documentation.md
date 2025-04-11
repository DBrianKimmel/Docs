# Documentation

[Back](./index.md)

The project tree is all contained in a folder called TopLevel.
This folder is located in Projects/MasterProject/.
The primary copy of this is on the Synology Nas under volume1.
The various trees of volume1 of the Synology NAS are mounted on the various computer and virtual computers under /NAS.

There are backup copies of the rop level project stored at/in:

* Synology NAS
* Proxy2 raid volume (5 3Tb drives)
* Removable drive attached to Proxy1
* Removable drive attached to Proxy2

Within the top level, all sensitive information is kept in ansible vault files.
These vault files are kept encrypted unless they are being actively edited.
