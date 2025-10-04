# Temp IP Addresses

* Name:     Docs  Network  1-TempIpAddrs.md
* Updated:  2025-09-13

* [DHCP Table](../../BasicAdmin/AutoUpdate/Code/playbooks/roles/35-dns-resolver/templates/dhcpd.conf)
* [Matter Codes](../../MatterThread/Docs/MatterCodes.md)
* [Pi-Hole reservations](../../BasicAdmin/AutoUpdate/Code/playbooks/roles/35-dns-resolver/templates/pi-reservations.txt)

## 10.87.0.0/20  0.0 - 15.z                 = 4096 addresses

This is the overall network.

## 10.87.0.0/21  .0.z - .7.z              = 2048 addresses

This is the non-vlan portion - Actually VLAN #1.

### 10.87.0.0/22  .0.z - .3.z             = 1024 addresses

#### 10.87.0.0/23  .0.z - .1.z            = 512 addresses

##### 10.87.0.0/24 (Network equipment)    = 256 addresses

This is the Network Equipment piece of the network.

    .0.0 - .0.63/26  Network gear (Routers, Switches, APs)
    .0.1 - .0.9     router
.1      router-04       A8:29:48:24:B7:58   ER707-M2 router
.2      controller-02   54:AF:97:0B:FD:F1   OC200 Controller
.3      router-03       xx:xx:xx:xx:xx:xx   ER605v1

    .0.10 - .0.29  Switches
.11     tpl-sw-11       60:A4:B7:CF:E3:28   Garage Irrigation
.12     tpl-sw-12       B0:A7:B9:A6:22:AA   Office Spare
.13     tpl-sw-13       60:A4:B7:CF:E6:85   Coat Closet Foyer
.14     tpl-sw-14       34:60:F9:EE:3A:69   Brian's Deskside
.15     tpl-sw-15       34:60:F9:C0:EA:B7   Garage Benchtop
.16     tpl-sw-16       34:60:F9:EF:C6:26   Office Closet
.17     tpl-sw-17       14:EB:B6:CE:DD:CF   Garage Rack
.18     tpl-sw-18       E4:FA:C4:8A:6D:5C   Office Desktop

    .0.30 - .0.39  Access Points
.31     tpl-ap-11       54:AF:97:C2:59:82   Foyer
.32     tpl-ap-12       54:AF:97:C2:6D:E2   Garage
.33     tpl-ap-13       9C:A2:F4:76:4F:D2   Lanai

    .0.40 - .0.40  Other
.41     cloudkey-01     74:83:c2:1d:26:01   Ubiquiti Networks Inc.

    .0.64 - .0.95/27    Laptops
.65     lap-2023        30:03:C8:13:74:6B  (W)
.66     lap-gar-01-e    84:A9:3E:5A:0D:BF
.67     Lap-Zbook       00:28:F8:78:5B:95  (W)
.68     lap_mar_01      40:1A:58:15:89:1E   Marcia's Laptop
.69     lap-2023-E      38:CA:84:66:33:A1  (W)
.70     lap-2023-W      9c:a2:f4:84:25:37  (W)

    .0.96 - .0.127/27
.100    dns-vip         x
.101    dhcp-vip        x
.102    mqtt-vip        Mqtt Broker vip

    .0.128 - .0.159/27
.129    Cell-01         9C:2E:7A:EC:CB:54   Brian's Cell (Unknown)
.130    Cell-02         9C:2E:7A:D8:23:D2   Marcia's Cell (Unknown)
.131    Cell-03         3A:87:59:BB:24:B5

    .0.160 - .0.191/27  Storage pools (all NFS)
.161    nas-01          00:11:32:7E:C4:35
.162    nas-01b         00:11:32:7E:C4:36
.165    nas-02          00:00:00:00:00:01
.166    nas-02b         00:00:00:00:00:02
Nas-R-01 is remote - used for off site storage
nas-r-02 is also remote.

    .0.192 - .0.223/27
.193    dock-sm-1       02.00.00
.194    dock-sm-2       02.00.00
.195    dock-sm-3       02.00.00

    .0.224 - .0.255/27

##### 10.87.1.xxx/24 (Servers, Computers)

    .1.0 - .1.31/27  Proxmox servers

    .1.1 - .1.9   Misc.
.1      reserved as thiis was an old gateway address so we will not us it in case something was not updated.
.3      dell-idrac-01   18:FB:7B:9A:96:6B
.5      Proxmox-02      B8:CA:3A:5C:1E:D0   ens18
.6      Proxmox-02B     B8:CA:3A:5C:1E:D1   ens19
.7      Proxmox-02C     B8:CA:3A:5C:1E:D2   ens20
.8      Proxmox-02D     B8:CA:3A:5C:1E:D3   ens21

.17     proxmox-01      E4:54:E8:D8:98:FA   ethernet
.18     proxmox-01w     8C:C8:4B:8C:70:B9   wifi

.11     tpl-sw-11       60:a4:b7:cf:e3:28  Having trouble getting this reassigned so leave it for a while.

    .1.32 - .1.63/27  Pi Computers - Ethernet
.33     pi-01           B8:27:EB:ED:90:E9
.34     pi-02 defunct?  B8:27:EB:E6:41:30
.35     pi-03           B8:27:EB:A0:03:CF
.36     pi-04           E4:5F:01:03:2B:7A
.37     pi-05 defunct?  B8:27:EB:62:15:78
.38     pi-06 defunct?  B8:27:EB:9D:D0:67
.39     pi-07           B8:27:EB:39:02:E9
.40     pi-08           B8:27:EB:BF:A4:97

.41     Pi-01-E         B8:27:EB:ED:90:E9
.42     Pi-02-E         B8:27:EB:E6:41:30
.43     Pi-03-E         B8:27:EB:A0:03:CF
.44     Pi-04-E         E4:5F:01:03:2B:7A
.45     Pi-05-E         B8:27:EB:62:15:78
.46     Pi-06-E         B8:27:EB:9D:D0:67
.48     Pi-08-E         B8:27:EB:BF:A4:97
.49     Pi-09-E         DC:A6:32:37:33:BC
.50     Pi-10-E         B8:27:EB:B3:46:6A
.51     Pi-11-E         B8:27:EB:E0:A4:57
.52     Pi-12-E         DC:A6:32:AE:2B:AE
.53     Pi-13-E         B8:27:EB:19:A3:31
.54     Pi-14-E         B8:27:EB:60:3C:99
.55     Pi-15-E         DC:A6:32:EF:2D:D6
.56     Pi-16-E         E4:5F:01:4C:AB:E8
.57     Pi-17-E         DC:A6:32:BF:D6:92
.58     Pi-18-E         DC:A6:32:BE:07:7B
.59     Pi-19-E         B8:27:EB:35:89:31

    .1.64 - .1.95/27
.65     pi-01-w         00:0F:54:10:60:F2
.66     pi-02-w         B8:27:EB:B3:14:65
.67     pi-03-w         B8:27:EB:F5:56:9A
.68     pi-04-w         E4:5F:01:03:2B:7C
.69     pi-05-w         B8:27:EB:37:40:2D
.70     pi-06-w         B8:27:EB:C8:85:32
.71     pi-07-w         B8:27:EB:6C:57:BC
.72     pi-08-w         B8:27:EB:EA:F1:C2
.73     pi-09-w         DC:A6:32:37:33:BC
.74     pi-10-w         B8:27:EB:B3:46:6A
.75     pi-11-w         B8:27:EB:E0:A4:57
.76     pi-12-w         DC:A6:32:AE:2B:AE
.77     pi-13-w         B8:27:EB:19:A3:31
.78     pi-14-w
.79     pi-15-w         DC:A6:32:EF:2D:D6
.80     pi-16-w         E4:5F:01:4C:AB:E8
.81     pi-17-w         DC:A6:32:BF:D6:92
.82     pi-18-w         DC:A6:32:BE:07:7C
.83     pi-19-w         B8:27:EB:35:89:31

    .1.96 - .1.127/27
.97     Printer-01      28:56:5A:80:4C:F2   HP Laserjet
.98     Printer-02      5C:60:BA:09:DA:F6   Inkjet
.101    hub-insteon-01  00:0E:F3:3B:73:EA   PiH     Insteon Hub
.102    Onkyo-01        00:09:B0:DD:21:73   PiH     Onkyo Corporation
.103    Shelly-01       8C:AA:B5:6D:E2:49   (Unknown) Foyer light
.104    HubSmartThings  28:6D:97:A3:3A:54   SAMJIN Co., Ltd. (Samsung hub)
.105    Irrigation-01   4C:A1:61:00:30:E5   Rain Bird Corporation
.108    Washer-01       FC:B9:7E:0D:a8:59   (Unknown)
.109    Drier-01        FC:B9:7E:17:36:08   (Unknown)
.110    Ecowitt-01      C8:C9:A3:16:AC:C3   Wx Dongle
.111    Hub-Philips-01  00:17:88:68:68:8F   Philips Lighting BV

    .1.128 - .1.159/27

    .1.160 - .1.191/27


    .1.192 - .1.223/27

.201    pi-hole-2       lxc on
.202    linkwarden-01   lxc
.203    pi-hole-03      lxc
.204    pi-hole-11      lxc
.211    dns-01
.212    dns-02
.213    dns-03

    .1.224 - .1.255/27

#### 10.87.2.xxx/23  .2.z - .3.z

##### 10.87.2.xxx/24 (Computers -secondary connection)

    .2.0 - .2.31/27

    2.11 - 2.19  Proxy-01 Ubuntu-serv-xx
.11     Ubuntu-Serv-01  AA:45:B0:38:E3:24
.12     Ubuntu-Serv-02
.13     Ubuntu-Serv-03  76:18:50:68:9D:67
.14     Ubuntu-Serv-04

    .2/32 - .2.63/27
.41     Pi-01-W         00:0F:54:10:60:F2
.42     Pi-02-W         B8:27:EB:B3:14:65
.43     Pi-03-W         B8:27:EB:F5:56:9A
.44     Pi-04-W         E4:5F:01:03:2B:7C
.45     Pi-05-W         B8:27:EB:37:40:2D
.46     Pi-06-W         B8:27:EB:C8:85:32
.48     Pi-08-W         B8:27:EB:EA:F1:C2
.49     Pi-09-W         DC:A6:32:37:33:BC
.50     Pi-10-W         B8:27:EB:B3:46:6A
.51     Pi-11-W         B8:27:EB:E0:A4:57
.52     Pi-12-W         DC:A6:32:AE:2B:AE
.53     Pi-13-W         B8:27:EB:19:A3:31
.54     Pi-14-W
.55     Pi-15-W         DC:A6:32:EF:2D:D6
.56     Pi-16-W         E4:5F:01:4C:AB:EA
.57     Pi-17-W         DC:A6:32:BF:D6:92
.58     Pi-18-W         DC:A6:32:BE:07:7C
.59     Pi-19-W         B8:27:EB:35:89:31

    .2.64 - .2.95/27    Proxy-01 Ethernet (ens18)
.65     dhcp-01         02:00:00:11:12:00
.66     dhcp-11         02:00:00:21:12:00
.67     dhcp-02         02:00:00:11:22:00
.68     dhcp-12         02:00:00:21:22:00

.69     dns-01          02:00:00:11:13:00
.70     dns-11          02:00:00:21:13:00
.71     dns-02          02:00:00:11:23:00
.72     dns-12          02:00:00:21:23:00

.80     Suse-01         02:00:00:01:21:01
.81     deb-11          02:00:00:11:10:00
.82     deb-12          02:00:00:11:20:00
.83     deb-13          02:00:00:11:30:00
.84     deb-14          02:00:00:11:40:00
.85     deb-15          02:00:00:11:50:00
.86     deb-16          02:00:00;11:60:00
.87     devel-11        02:00:00:11:11:00
.88     devel-12        02:00:00:11:21:00
.89     devel-esp-11    02:00:00:11:17:00

    .2.96 - .2.127/27   Proxy-02 Ethernet (ens18)
.97     deb-21          02:00:00:21:10:00
.98     deb-22          02:00:00:21:20:00
.99     deb-23          02:00:00:21:30:00
.100    deb-24          02:00:00:21:40:00
.101    deb-25          02:00:00:21:50:00
.102    deb-26          02:00:00:21:60:00
.109    devel-11        02:00:00:21:11:00
.110    devel-12        02:00:00:21:21:00
.111    devel-esp-11    02:00:00:21:17:00
.121    ubuntu-01       02:00:00:11:16:00
.122    ubuntu-02       02:00:00:11:26:00
.123    ubuntu-03       02:00:00:11:36:00
.124    ubuntu-04       02:00:00:11:46:00
.125    ubuntu-05       02:00:00:11:56:00
.126    ubuntu-06       02:00:00:11:66:00

    .2.128 - .2.159/27  Proxy-02 Ethernet (ens19)
.129    deb-21b         02:00:00:12:10:00
.130    deb-22b         02:00:00:12:20:00
.131    deb-23b         02:00:00:12:30:00
.132    deb-24b         02:00:00:12:40:00
.133    deb-25b         02:00:00:12:50:00
.135    deb-11b         02:00:00:22:10:00
.153    ubuntu-01b      02:00:00:12:16:00
.154    ubuntu-02b      02:00:00:12:26:00
.155    ubuntu-03b      02:00:00:12:36:00
.156    ubuntu-04b      02:00:00:12:46:00
.157    ubuntu-05b      02:00:00:12:56:00
.158    ubuntu-06b      02:00:00:12:66:00

    .2.160 - .2.191/27  Proxy-02 Ethernet (ens20)
.161    deb-21c         02:00:00:13:10:00
.164    deb-24c         02:00:00:13:40:00
.165    deb-25c         02:00:00:13:50:00
.167    deb-11c         02:00:00:23:10:00
.185    ubuntu-01c      02:00:00:13:16:00
.186    ubuntu-02c      02:00:00:13:26:00
.187    ubuntu-03c      02:00:00:13:36:00
.188    ubuntu-04c      02:00:00:13:46:00
.189    ubuntu-05c      02:00:00:13:56:00
.190    ubuntu-06c      02:00:00:13:66:00

    .2.192 - .2.223/27  Proxy-02 Ethernet (ens21)
.193    deb-21d         02:00:00:14:10:00
.196    deb-24d         02:00:00:14:40:00
.197    deb-25d         02:00:00:14:50:00
.199    deb-11d         02:00:00:24:10:00
.217    ubuntu-01d      02:00:00:14:16:00
.218    ubuntu-02d      02:00:00:14:26:00
.219    ubuntu-03d      02:00:00:14:36:00
.220    ubuntu-04d      02:00:00:14:46:00
.221    ubuntu-05d      02:00:00:14:56:00
.222    ubuntu-06d      02:00:00:14:66:00

    .2.224 - .2.255/27  (wifi)
.225    lap-gar-01-w    Xxx

##### 10.87.3.xxx/24 (Other Sensors/Equipment)

    .3.0 - .3.31/27  A/V equipment
.10     Tv-01           9C:8C:6E:14:D3:7B   L/R Samsung Electronics Co.,Ltd
.11     Firestick-11    88:71:E5:6B:DA:00   Serial: G070L80663641VH3    Primary Bedroom
.12     Firestick-12    58:A8:E8:6b:DC:15   Serial: G4N2JM0243840PCQ    L/R-C
.13     Firestick-13    AC:63:BE:F2:C2:56   Serial: G070L80870170MHH    Lanai TV
.14     Firestick-14    38:F7:3D:C8:A2:E3   Serial: G070L81473670R0U    Middle Guest Bedroom
.xx  1  Firestick-15    10:AE:60:15:C5:0F   Serial: 7094191653071FED    CT Lower room
.xx  2  Firestick-16    38:F7:3D:70:C4:9C   Serial: G070L81473660T7C    PP Guest-1
.xx  5  Firestick-17    4C:EF:C0:85:92:FE   Serial: G070NR13750713KK    Living Room
.xx  7  FireTv          B8:3D:4E:7B:73:17   Serial: G0V0Q3007167000S    Front Guest Bedroom
.xx  8  Firestick-18    FC:D7:49:3E:CF:4D   Serial: G071R2093072004S    Marcia's
.xx  9  Firestick-93    0C:DC:91:EB:EF:BB   Serial: G4N2JM0141671J9F    Travel Box
.xx     Firestick-91    xx                  Serial: ee                  Travel Box

    .3.32 - .3.63/27  Alexa Echo Dots
.33     Echo-Dot-01     18:74:2E:E2:84:7A   Serial: G090LF10728727VL    PP Office
.34     Echo-Dot-02     80:0C:F9:CB:B6:B6   Serial: G6G1ET1420321FPB    Brian's Couch - White Ball w/time
.35     Echo-Dot-03     44:00:49:A4:7B:07   Serial: G090LF11833406T5    PP MBR
.36     Echo-Dot-04     40:B4:CD:86:CB:0D   Serial: G090L90970720FQ5    04 Garage
.37     Echo-Dot-05     B0:FC:0D:C7:F4:E5   Serial: G090LF11809505EJ    05 Garage
.38     Echo-Dot-06     20:BE:B8:E5:53:EA   Serial: G8G22H0843720C1G    06 Office
.39     Echo-Dot-07     80:FC:0D:45:75:A0   Serial: G090LF11809505KL    07 Garage
.yy     Echo  Offline   50:F5:DA:3B:8A:81  6D:E2:49 Serial: G090L9096456100V    PP LR
.41     Echo-Show-01    20:BE:B8:74:E9:46   Serial: G6G2R4135065002D    Kitchen/Office
.62     kindle-01       B0:CF:CB:97:18:CB   Serial: G092AQ05330602BM    Marcia's Kindle
    .3.64 - .3.95/27  Services (load Balanced)
.65     vaultwarden-01  02:02:02:9A:3C:1E   lxc-803
.66
.67

    .3.96 - .3.127/27  Services (load Balanced) (VIPs)
.97     pi-hole         dns-02
.98
.99
.100    pi-hole-a       dns-01
.101
.127

    .3.128 - .3.159/27  Docker Swarm nodes
.129    dock-sm-1       02:00:00:AA:22:01   vm on proxy-01

    .3.160 - .3.191/27

    .3.192 - .3.223/27
.193    GDO-01          2C:D2:6B:49:69:E9   Chamberlain Garage Door Opener
.194                    18:74:2e:e2:84:7a   Amazon Technologies Inc.
.199    EchoBall-01     80:0c:f9:cb:b6:b6   7.133   (Unknown)
.200    Pi-03-e         b8:27:eb:a0:03:cf   Raspberry Pi Foundation
.201
.202    Pi-08-w         B8:27:EB:EA:F1:C2   Raspberry Pi Foundation
.203    fire-xx         B8:3D:4E:7B:73:17   Guest BR  Shenzhen Cultraview Digital Technology Co.,Ltd Shanghai Branch

    .3.224 - .3.255/27
.3.225  deb-11          02:00:00:A1:11:11   Debian on proxy-01
.3.226  deb-12
.3.227  deb-13
.3.228  deb-14
.3.229  deb-15
.3.233  deb-19

### 10.87.4.xxx/22  .4.z - .7.z

#### 10.87.4.xxx/23  .4.z - .5.z

##### 10.87.4.xxx/24 (Controllers)

   .4.0 - .4.15  echo equipment

   .4.16 - .4.31  firestick equipment

   .4.32 - .4.47  misc equipment
.33     adt-01          B8:2C:A0:A0:7D:36   Resideo (ADT panel}
.34     wybot-01        F0:9E:9E:A9:F3:78   Pool Robot

   .4.48 - .4.63  xxx equipment

   .4.64 - .4.127  Outlets equipment
.4.65   plug-03         00:31:92:D9:47:68   Brian's Couch (Unknown)
.4.66   power-01        40:AE:30:40:1C:65   Kasa Power Strip #01 Garage
.4.67   power-02        40:AE:30:40:1C:55   Kasa Power Strip #02 Office
.4.68   power-03        B0:19:21:DF:8A:98   Kasa Power Strip #03 Office Desk
.4.69   power-04        B0:19:21:DF:88:78   Kasa Power Strip #04 Christmas Village
.70     plug-41         60:83:E7:05:8E:9B   Tapo Smart Plug P125M #41
.71     plug-11         98:BA:5F:61:FB:4F   Smart Plug  KP125M  2188-172-0951 Garage sw-11
.72     plug-12         98:BA:5F:62:08:F1   Smart Plug  KP125M  3412-982-5942 Office
.73     plug-13         98:BA:5F:62:09:81   Smart Plug  KP125M  2627-583-7688 Games Room Lamp
.74     plug-14         98:BA:5F:61:FB:C2   Smart Plug  KPqw5M  3152-183-5811 Music Room Lamp

   .4.128 - .4.191  Light Switch equipment
.4.129  lanai-bath-fan  BC:07:1D:09:40:58   Lanai Bathroom Fan          Tapo S505 Matter
.4.130  shed-01         A8:42:A1:0F:56:56   Shed Light                  Tapo HS200
.4.131  lanai-bath-lgt  F0:09:0D:FE:BD:AF   Lanai Bathroom Light        Tapo TS25 Matter
.4.132  xxx             BC:07:1D:09:44:0E   Main Bathroom Fan Switch    Tapo S505 Matter
.4.133  xxx             F0:09:0D:FE:D9:16                               Tapo TS25 Matter
.4.134  xxx             F0:09:0D:FE:BC:09                               Tapo TS25 Matter
.4.135  xxx             F0:09:0D:FE:C7:88   Patio Lights                Tapo TS25 Matter
.4.136  xxx             30:68:93:BE:EF:C6                               Tapo S515D Matter 3-way Light (3009-475-8911)

   .4.192 - .4.207  xxx equipment
   .4.208 - .4.223  xxx equipment

   .4.224 - .4.239  Networks defined for container
4.224/29    Postgres

   .4.240 - .4.255  xxx equipment

##### 10.87.5.xxx/24

    .5.0   - .5.31/27
    .5.32  - .5.63/27
    .5.64  - .5.95/27
    .5.96  - .5.127/27
    .5.128 - .5.159/27
    .5.160 - .5.191/27
    .5.192 - .5.223/27
    .5.224 - .5.255/27

.81     Camera-01       EC:71:DB:33:A8:51
.82     Camera-02       EC:71:DB:20:40:E0
.83     Camera-03       EC:71:DB:9B:02:6E
.84     Camera-04       EC:71:DB:20:4D:B0
.85     Camera-05       EC:71:DB:0C:7E:E1
.86     Camera-06       EC:71:DB:EC:C6:56
.101    Doorbell-01     EC:71:DB:11:2B:B1

#### 10.87.6.xxx/23  .6.z - .7.z

##### 10.87.6.xxx/24

    .0.0   - .0.31/27
    .0.32  - .0.63/27
    .0.64  - .0.95/27
    .0.96  - .0.127/27
    .0.128 - .0.159/27
    .0.160 - .0.191/27
    .0.192 - .0.223/27
    .0.224 - .0.255/27

.6.23                   80:1F:02:D3:96:0E       Edimax Technology Co. Ltd.
.6.23                   F8:77:B8:48:47:06       Samsung Electronics Co.,Ltd
.6.41   laura-01        8e:d4:40:71:ff:cd Laura's ?
.6.44   laura-02        3e:05:c8:04:1b:aa Laura's Watch
.6.40   laura-03        d6:3f:c5:c9:80:79 Laura's Mac computer
.6.42   laura-04        42:66:fc:23:f6:df Joellen's cell
.6.31   joellen-01      b0:cf:cb:97:18:cb ???

##### 10.87.7.xxx/24

   .7.0 - .7.127    un Addresses
.1      dns-v           DNS vip
.12     mqtt-vip        Mqtt Broker vip
.13     dash-v          Dashboard

   .7.128 - .7.254  DHCP for new devices
.128                    80:0c:f9:cb:b6:b6   Amazon Technologies Inc.
.130                    80:5b:65:17:d6:59   LG Innotek
.131                    fc:d7:49:3e:cf:4d   (Unknown)
.142                    E2:FA:E9:23:3A:C9   (Unknown: locally administered)

## 10.87.8.xxx/21  .8.z - 15.z

### 10.87.8.xxx/22  .8.z - 11.z

#### 10.87.8.xxx/23  .8.z - 9.z

#### 10.87.8.xxx/24     Pihole network

#### 10.87.9.xxx/24     Camera VLAN interface

##### 10.87.10.xxx/24 - Management VLan (10)

##### 10.87.11.xxx/24 - CCC  VLan (10)

##### 10.87.12.xxx/24 - DDD  VLan (10)

##### 10.87.13.xxx/24 - EEE  VLan (10)

##### 10.87.14.xxx/24 - FFF  VLan (10)

##### 10.87.15.xxx/24 - GGG  VLan (10)

## References

* [IPv6](./3-IPv6Addresses.md)
