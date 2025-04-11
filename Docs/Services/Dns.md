# DNS

[Back](index.md)

For DNS services I have tried a number of ideas:

* Pi-Hole in LXC
* Pi-Hole Docker container in VM
* Bind-9 in Docker container in VM

After finding out the limitations, I am settling on Pi-Hole running as a Docker container on a VM.
In A LXC running unprivileged mode, I could not add a NFS mount to back up the settings.
Bind-9 was too much manual configuration to add all my devices and to try to add VIPs so I gave up on that approach.

[Pi-Hole](../../Containers/Homelab/Dns/Pi-Hole/Docs/index.md)
