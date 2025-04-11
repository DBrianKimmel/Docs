# Cloudflare

[Back](index.md)

Cloudflare is used to provide managed dns for the PinkPoppy.Net domain.

## Tunnels

Tunnels provide a method of remotely accessing the internal network.

One tunnel running on deb-01.
One tunnel running on Laptop-Zbook as mobile
One tunnel running on linode
One tunnel running on Alki as backup

## WARP

* download warp
* install warp
* warp-cli register
* warp-cli connect
* curl <https://www.cloudflare.com/cdn-cgi/trace/> verify warp=on
*

REF <https://developers.cloudflare.com/warp-client/get-started/linux/>

## Linux desktop client

You have two ways of installing WARP on Linux, depending on the distro you are using:

    Find the latest WARP client.
        Package repository

### APT/YUM repository

    Install the cloudflare-warp package that suits your distro:
        apt-based OS (like Ubuntu): sudo apt install cloudflare-warp.
        yum-based OS (like CentOS or RHEL): sudo yum install cloudflare-warp.

If you get an error message when trying to install via the terminal, download the package that suits your distro from the package repository

### Using WARP

The command line interface is the primary way to use WARP.

### Initial Connection

To connect for the very first time you must call register first:

Register the client

```bash
warp-cli register.
```

Connect

```sh
warp-cli connect
```

Run

```sh
curl https://www.cloudflare.com/cdn-cgi/trace/
```

and verify that warp=on.

### Always stay connected

If you want to always stay connected to WARP you must call enable-always-on.
This is the cli equivalent to switching the toggle switch to the on position in our GUI apps.

To enable this feature, run:

```sh
warp-cli enable-always-on
```
​​

### Switching modes

You can use warp-cli set-mode --help to get a list of the modes to switch between.
For example:

    DNS only mode via DoH: warp-cli set-mode doh.
    WARP with DoH: warp-cli set-mode warp+doh.

### Using 1.1.1.1 for Families

The Linux client supports all 1.1.1.1 for Families modes, in either WARP on DNS-only mode:

    Families mode off: warp-cli set-families-mode off
    Malware protection: warp-cli set-families-mode malware
    Malware and adult content: warp-cli set-families-mode full

### Additional commands

A complete list of all supported commands can be found by running:

warp-cli --help

### Feedback

You can find logs required to debug WARP issues by running sudo warp-diag. This will place a warp-debugging-info.zip file in the path from which you ran the command.

To report bugs or provide feedback to the team use the command sudo warp-diag feedback. This will submit a support ticket.
