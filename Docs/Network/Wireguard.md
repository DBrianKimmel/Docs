# Wireguard

[Back](index.md)

## References

* Installin [Netmaker](https://www.youtube.com/watch?v=X-BYDYoM_3w)
* [WebSite](https://www.netmaker.io/)

## Installing

[ref](https://www.linuxbabe.com/ubuntu/wireguard-vpn-server-ubuntu)

Install wireguard.
Generally use the package manager to install it.

### Ubuntu

```bash
sudo apt install wireguard
```

### Debian

```bash
sudo apt install wireguard
```

## Configuration

### Key Generation

``` bash
cd /etc/wireguard
wg genkey | tee privatekey | wg pubkey > publickey
```

Edit the configuration file wg0.conf

``` ini
# Name sg0.conf
# Updated: 2022-10-12

[Interface]
    # Brian's Z-Book laptop
    PrivateKey = PrivateKeyTd2iEQPm43ibb7FzGZIMPzg3SufZ+ZWHU=
    ListenPort = 51820
    Address    = 10.13.0.2/24
    PostUp   = iptables -A FORWARD -i %i -j ACCEPT
    PostUp   = iptables -A FORWARD -o %i -j ACCEPT
    PostUp   = iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE
    PostDown = iptables -D FORWARD -i %i -j ACCEPT; iptables -D FORWARD -o %i -j ACCEPT; iptables -t nat -D POSTROUTING -o eth0 -j MASQUERADE

[Peer]
    # Ubuntu Linode Server
    PublicKey  = KOjceYFJc60rINPef0XikwJ315qgCzSJoM2Q1iSHEhU=
    Endpoint   = 173.230.139.213:51820
    #AllowedIPs = 0.0.0.0/0 # Forward all traffic to server
    AllowedIPs = 10.13.0.0/24

[Peer]
    # deb-21.pinkpoppy.net
    PublicKey  = H+tgZruATwww29GIhd/RaE8oDpvMiJzupCCEBy/ivBY=
    Endpoint   = 172.16.23.151:51820
    AllowedIPs = 10.13.0.0/24

### END DBK
```

## 4. Enable IP Forwarding on the Server

In order for the VPN server to route packets between VPN clients and the Internet, we need to enable IP forwarding.
Edit sysctl.conf file.

sudo nano /etc/sysctl.conf

Add the following line at the end of this file or uncomment it if it is commented out.

net.ipv4.ip_forward = 1

Save and close the file.
Then apply the changes with the below command.
The -p option will load sysctl settings from /etc/sysctl.conf file.
This command will preserve our changes across system reboots.

sudo sysctl -p

## 5. Configure IP Masquerading on the Server

We need to set up IP masquerading in the server firewall, so that the server becomes a virtual router for VPN clients.
I will use UFW, which is a front end to the iptables firewall.
Install UFW on Ubuntu with:

```bash
sudo apt install ufw
```

First, you need to allow SSH traffic.

```bash
sudo ufw allow 22/tcp
```

Next, find the name of your server’s main network interface.

```bash
ip -c a
```

As you can see, it’s named enp3s0 on my Ubuntu server.

![ubuntu wireguard firewall setup](wireguard-images/image-01.png)

To configure IP masquerading, we have to add iptables command in a UFW configuration file.

```bash
sudo nano /etc/ufw/before.rules
```

By default, there are some rules for the filter table.
Add the following lines at the end of this file.
Replace enp3s0 with your own network interface name.

```bash
# NAT table rules
*nat
:POSTROUTING ACCEPT [0:0]
-A POSTROUTING -s 10.10.10.0/24 -o enp3s0 -j MASQUERADE

# End each table with the 'COMMIT' line or these rules won't be processed
COMMIT
```

In Nano text editor, you can go to the end of the file by pressing Ctrl+W, then pressing Ctrl+V.

![ubuntu wireguard UFW NAT table POSTROUTING MASQUERADE](images/wireguard-image-02.png)

The above lines will append (-A) a rule to the end of POSTROUTING chain of the nat table.
It will link your virtual private network with the Internet.
And also hide your network from the outside world.
So the Internet can only see your VPN server’s IP, but can’t see your VPN client’s IP,
 just like your home router hides your private home network.

Make sure there are no spaces at the beginning of each line.

By default, UFW forbids packet forwarding.
We can allow forwarding for our private network.
Find the ufw-before-forward chain in this file and add the following 3 lines,
 which will accept packet forwarding if the source IP or destination IP is in the 10.10.10.0/24 range.

```bash
# allow forwarding for trusted network
-A ufw-before-forward -s 10.10.10.0/24 -j ACCEPT
-A ufw-before-forward -d 10.10.10.0/24 -j ACCEPT
```

![ufw allow packet fowarding](images/wireguard-image-03.png)

Save and close the file.
Then enable UFW.

```bash
sudo ufw enable
```

If you have enabled UFW before, then you can use systemctl to restart UFW.

```bash
sudo systemctl restart ufw
```

Now if you list the rules in the POSTROUTING chain of the NAT table by using the following command:

```bash
sudo iptables -t nat -L POSTROUTING
```

You can see the Masquerade rule.

![wireguard-IP-Masquerading-ufw-ubuntu](images/wireguard-image-04.png)

It can take some time for UFW to process the firewall rules.
If the masquerade rule doesn’t show up, then restart UFW again (sudo systemctl restart ufw).

## 6: Install a DNS Resolver on the Server

Since we specify the VPN server as the DNS server for client, we need to run a DNS resolver on the VPN server.
We can install the bind9 DNS server.

```bash
sudo apt install bind9
```

Once it’s installed, BIND will automatically start.
You can check its status with:

```bash
systemctl status bind9
```

Sample output:

```text
● named.service - BIND Domain Name Server
     Loaded: loaded (/lib/systemd/system/named.service; enabled; vendor preset: enabled)
     Active: active (running) since Sun 2020-05-17 08:11:26 UTC; 37s ago
       Docs: man:named(8)
   Main PID: 13820 (named)
      Tasks: 5 (limit: 1074)
     Memory: 14.3M
     CGroup: /system.slice/named.service
             └─13820 /usr/sbin/named -f -u bind
```

If it’s not running, start it with:

```bash
sudo systemctl start bind9
```

Edit the BIND DNS server’s configuration file.

```bash
sudo nano /etc/bind/named.conf.options
```

Add the following line to allow VPN clients to send recursive DNS queries.

allow-recursion { 127.0.0.1; 10.10.10.0/24; };

![wireguard BIND DNS resolver](images/wireguard-image-6-01.png)

Save and close the file.
Then edit the /etc/default/named files.

```bash
sudo nano /etc/default/named
```

Add -4 to the OPTIONS to ensure BIND can query root DNS servers.

```bash
OPTIONS="-u bind -4"
```

Save and close the file.

By default, BIND enables DNSSEC, which ensures that DNS responses are correct and not tampered with.
However, it might not work out of the box due to trust anchor rollover and other reasons.
To make it work properly, we can rebuild the managed key database with the following commands.

```bash
sudo rndc managed-keys destroy
sudo rdnc reconfig
```

Restart BIND9 for the changes to take effect.

```bash
sudo systemctl restart bind9
```

Then you need to run the following command to allow VPN clients to connect to port 53.

```bash
sudo ufw insert 1 allow in from 10.10.10.0/24
```

## 7. Open WireGuard Port in Firewall

Run the following command to open UDP port 51820 on the server.

```bash
sudo ufw allow 51820/udp
```

## 8. Start WireGuard

### server

Run the following command on the server to start WireGuard.

```bash
sudo systemctl start wg-quick@wg0.service
```

Enable auto-start at system boot time.

```bash
sudo systemctl enable wg-quick@wg0.service
```

Check its status with the following command.
Its status should be active (exited).

```bash
systemctl status wg-quick@wg0.service
```

Now WireGuard server is ready to accept client connections.

### Client

Start WireGuard.

```bash
sudo systemctl start wg-quick@wg-client0.service
```

Enable auto-start at system boot time.

```bash
sudo systemctl enable wg-quick@wg-client0.service
```

Check its status:

```bash
systemctl status wg-quick@wg-client0.service
```

Now go to this website: <https://icanhazip.com/> to check your public IP address.
If everything went well, it should display your VPN server’s public IP address instead of your client computer’s public IP address.

You can also run the following command to get the current public IP address.

curl <https://icanhazip.com>

## Troubleshooting Tips

### Check if Port 51820 is open

### Can’t ping

You can ping from the VPN client to VPN server (ping 10.10.10.1) to see if the tunnel works.
If you see the following error message in the ping,

```bash
ping: sendmsg: Required key not available
```

it might be that the AllowedIPs  parameter is wrong, like a typo.
After fixing the typo, restart both the VPN server and VPN client.

Another reason might be that you forgot to add ListenPort = 51820 in the server config file.
