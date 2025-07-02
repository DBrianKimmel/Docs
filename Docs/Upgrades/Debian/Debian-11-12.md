# Upgrade Debian 11 to 12

[Back](../index.md)

## Update Current Debian 11

```bash
sudo apt update
sudo apt upgrade
sudo apt full-upgrade
sudo apt --purge autoremove

# Check if any additional packages currently installed on our system are from somewhere other than the official Debian 11 repositories.
sudo apt list '?narrow(?installed, ?not(?origin(Debian)))'

# Check for packages that, for some reason, you have specified not to be updated.
sudo apt-mark showhold

# If needed.
sudo apt-mark unhold package_name

# It is a good practice before updating the software repositories’ configuration files to back up the current ones first.
mkdir ~/apt
cp /etc/apt/sources.list ~/apt
cp -r /etc/apt/sources.list.d/ ~/apt

```

## Update the repositories lists

```bash
# Now you can update the current Debian 11 “Bullseye” repositories to those of Debian 12 “Bookworm.”
sudo sed -i 's/bullseye/bookworm/g' /etc/apt/sources.list
sudo sed -i 's/bullseye/bookworm/g' /etc/apt/sources.list.d/*

# The above commands will replace the “bullseye” keyword with “bookworm” in software repository files.
# Additionally, open the “/etc/apt/sources.list” file and add after each repository the new Debian 12’s “non-free-firmware” one.
```

## Perform a  minimal upgrade

```bash
sudo apt update
sudo apt upgrade --without-new-pkgs
```

## Perform a full upgrade

```bash
sudo apt full-upgrade
sudo reboot
```

## Clean up obsolete packages

```bash
sudo apt --purge autoremove
```

## Add extra repositories

```bash
sudo rm -Rf /etc/apt/sources.list.d/zabbix.list

wget https://repo.zabbix.com/zabbix/7.4/release/debian/pool/main/z/zabbix-release/zabbix-release_latest_7.4+debian12_all.deb
sudo dpkg -i zabbix-release_latest_7.4+debian12_all.deb
sudo apt-get update
```

## References

* [Ref 1](https://www.debian.org/releases/bookworm/amd64/release-notes/ch-upgrading.en.html)
