# Temp IP Addresses

* Name: /NAS/Projects/Master-Project/TopLevel/Docs/Network/1-TempIpAddrs.md
* Updated:  2024-09-16

* house.pinkpoppy.net

## 10.87.0.0/16  .0.0 - 255.z               = 65536 addresses

## 10.87.0.0/17  .0.0 - .127.z              = 32768 addresses

## 10.87.0.0/18  0.0 - 63.z                 = 16384 addresses

## 10.87.0.0/19  0.0 - 31.z                 = 8192 addresses

## 10.87.0.0/20  0.0 - 15.z                 = 4096 addresses

## 10.87.0.0/21  .0.z - .7.z              = 2048 addresses

### 10.87.0.0/22  .0.z - .3.z             = 1024 addresses

#### 10.87.0.0/23  .0.z - .1.z            = 512 addresses

##### 10.87.0.0/24 (Network equipment)    = 256 addresses

    .0.1 - .0.9     router
.0      rtr-04          xx.xx.xx.xx.xx.xx   ER707-M2 router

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


    .0.50 - .0.69  Cell Phones
.50     Cell-01         9C:2E:7A:EC:CB:54   Brian's Cell (Unknown)
.51     Cell-02         9C:2E:7A:D8:23:D2   Marcia's Cell (Unknown)
.52     Cell-03         3a:87:59:bb:24:b5

.52     x               40:1A:58:15:89:1E   Marcia's Laptop


##### 10.87.1.xxx/24 (Servers, Computers)

    .1.1 - .1.9  Gateway, Misc.
.1      tpl-rtr-001-01  10:27:F5:E7:79:67
.2      tpl-ctl-01      54:AF:97:0B:FD:F1
.3      iDRAC           18:FB:7B:9A:96:6B
.4      Proxmox-01      E4:54:E8:D8:98:FA
.5      Proxmox-02A     B8:CA:3A:5C:1E:D0   ens18
.6      Proxmox-02B     B8:CA:3A:5C:1E:D1   ens19
.7      Proxmox-02C     B8:CA:3A:5C:1E:D2   ens20
.8      Proxmox-02D     B8:CA:3A:5C:1E:D3   ens21

    .1.10 - .1.39  Unassigned
.11     tpl-sw-11       60:a4:b7:cf:e3:28

    .1.40 - .1.59  pi
.41     Pi-01-E         B8:27:EB:ED:90:E9
.42     Pi-02-E         B8:27:EB:E6:41:30   1.167
.43     Pi-03-E         B8:27:EB:A0:03:CF
.44     Pi-04-E         E4:5F:01:03:2B:7A   1.116
.45     Pi-05-E         B8:27:EB:62:15:78
.46     Pi-06-E         B8:27:EB:9D:D0:67
.47     Pi-07-E         B8:27:EB:39:02:E9
.48     Pi-08-E         B8:27:EB:BF:A4:97
.49     Pi-09-E         DC:A6:32:37:33:BC
.50     Pi-10-E         B8:27:EB:B3:46:6A
#.51     Pi-11-E         B8:27:EB:E0:A4:57
.52     Pi-12-E         DC:A6:32:AE:2B:AE
.53     Pi-13-E         B8:27:EB:19:A3:31
.54     Pi-14-E         B8:27:EB:60:3C:99
.55     Pi-15-E         DC:A6:32:EF:2D:D6
.56     Pi-16-E         E4:5F:01:4C:AB:E8
.57     Pi-17-E         DC:A6:32:BF:D6:92
.58     Pi-18-E         DC:A6:32:BE:07:7B
.59     Pi-19-E         B8:27:EB:35:89:31

    .1.60 - .1.69
.61     Ubuntu-01       02:00:00:01:05:01
.62     Ubuntu-02       02:00:00:01:05:02
.63     Ubuntu-03       02:00:00:01:05:03
.64     Ubuntu-04       02:00:00:01:05:04
.65     Ubuntu-05       02:00:00:01:05:05
.66     Ubuntu-06       02:00:00:01:05:06

    .1.70 - .1.79
.71     Deb-01          02:00:00:01:09:01
.72     Deb-02          02:00:00:01:09:02
.73     Deb-03          02:00:00:01:09:03
.74     Deb-04          02:00:00:01:09:04
.77     devel-01        02:00:00:01:09:07
.78     devel-11        02:00:00:01:09:08

    .1.80 - .1.89      Laptops
.81     lap-2023        30:03:C8:13:74:6B  (W)
.82     lap-gar-01-e    84:A9:3E:5A:0D:BF
.83     Lap-Zbook       00:28:F8:78:5B:95  (W)
.84     lap_mar_01      40:1A:58:15:89:1E   Marcia's Laptop

    .1.90 - .1.99      Storage/Printers
.90     Nas-01 A        00:11:32:7E:C4:35
.91     Nas-01 B        00:11:32:7E:C4:36
.95     Printer-01      28:56:5A:80:4C:F2   HP Laserjet
.96     Printer-02      5C:60:BA:09:DA:F6   Inkjet

    .1.100 - .1.199         DHCP
.101    hub-insteon-01  00:0E:F3:3B:73:EA   PiH     Insteon Hub
.102    Onkyo-01        00:09:B0:DD:21:73   PiH     Onkyo Corporation
.103    Shelly-01       8C:AA:B5:6D:E2:49   (Unknown) Foyer light
.104    HubSmartThings  28:6D:97:A3:3A:54   SAMJIN Co., Ltd. (Samsung hub)
.105    Irrigation-01   4C:A1:61:00:30:E5   40.11   Rain Bird Corporation
.106    Hub-wx-01       24:C8:6E:0B:4C:44   Chaney Instrument Co. (Accurite)
.107    Dot-02          80:0C:F9:CB:B6:B6   7.133   Serial: G6G1ET1420321FPB    Living Room
.108    Washer-01       FC:B9:7E:0D:a8:59   (Unknown)
.109    Drier-01        FC:B9:7E:17:36:08   40.14   (Unknown)
.110    Ecowitt-01      C8:C9:A3:16:AC:C3   Wx Dongle
.111    Hub-Philips-01  00:17:88:68:68:8F   3.184  Philips Lighting BV
.112    kasa-ps-01      40:AE:30:40:1C:65   Kasa Power Strip #01 Garage
.113    kasa-ps-02      40:AE:30:40:1C:55   Kasa Power Strip #02 Office
.114    kasa-ps-04      B0:19:21:DF:88:78   Kasa Power Strip #04 Christmas Village
.115    kasa-ps-03      B0:19:21:DF:8A:98   Kasa Power Strip #03 Office Desk

.xxx    PoolRobot
.102    Cloudkey-01     74:83:c2:1d:26:01   7.140   Ubiquiti Networks Inc.
.104    Amazon          18:74:2E:E2:84:7A
.106    Amazon          44:00:49:A4:7B:07   Amazon Technologies Inc.
.125    sdr-01          00:E0:4C:69:26:B4   REALTEK SEMICONDUCTOR CORP.
.126    GDO-01          2C:D2:6B:49:69:E9   7.139   Chamberlain Garage Door Opener
.127    Amazon-11       4C:EF:C0:85:92:FE   3.188  Amazon Technologies Inc.
.133    HubAccurite-01  24:C8:6E:0B:4C:44   Chaney Instrument Co.
.134    pi-12-e         DC:A6:32:AE:2B:AE
.137    pi-03-e         B8:27:EB:A0:03:CF

.1xx    Printer-02      5C:60:BA:09:DA:F6   (Unknown)
.1xx    Firestick       B8:3D:4E:7B:73:17   40.43   Front Guest Bedroom
.1xx    Laptop-Zbook    00:28:F8:78:5B:95   1.83    Intel Corporate

    .1.200 - 1.254  DHCP
.201    pi-hole-2       lxc on
.202    linkwarden-01   lxc
.203    pi-hole-03      lxc
.204    pi-hole-11      lxc
.211    dns-01
.212    dns-02
.213    dns-03

#### 10.87.2.xxx/23  .2.z - .3.z

##### 10.87.2.xxx/24 (Computers -secondary connection)

    2.11 - 2.19  Proxy-01 Ubuntu-serv-xx
.11     Ubuntu-Serv-01  AA:45:B0:38:E3:24
.12     Ubuntu-Serv-02
.13     Ubuntu-Serv-03  76:18:50:68:9D:67
.14     Ubuntu-Serv-04

    .2.40 - 2.59  pi-xx-w
.41     Pi-01-W         00:0F:54:10:60:F2
.42     Pi-02-W         B8:27:EB:B3:14:65
.43     Pi-03-W         B8:27:EB:F5:56:9A
.44     Pi-04-W         E4:5F:01:03:2B:7C
.45     Pi-05-W         B8:27:EB:37:40:2D
.46     Pi-06-W         B8:27:EB:C8:85:32
.47     Pi-07-W         B8:27:EB:39:02:E9
.48     Pi-08-W         B8:27:EB:EA:F1:C2
.49     Pi-09-W         DC:A6:32:37:33:BC
.50     Pi-10-W         B8:27:EB:B3:46:6A
.51     Pi-11-W         B8:27:EB:E0:A4:57
.52     Pi-12-W         DC:A6:32:AE:2B:AE
.53     Pi-13-W         B8:27:EB:19:A3:31
.54     Pi-14-W
.55     Pi-15-W         DC:A6:32:EF:2D:D6
.56     Pi-16-W         E4:5F:01:4C:AB:E8
.57     Pi-17-W         DC:A6:32:BF:D6:92
.58     Pi-18-W         DC:A6:32:BE:07:7C
.59     Pi-19-W         B8:27:EB:35:89:31

    .2.60 - 2.79  suse-xx
.61     Suse-01         02:00:00:01:21:01

    .2.128 - .2.143     Deb-xx (ens19) /28
.129    Deb-01-b        02:00:00:01:0A:01
.130    Deb-02-b        02:00:00:01:0A:02
.133    Deb-05-b        02:00:00:01:0A:05

    .2.144 - .2.159     Deb-xx (ens20)

    .2.160 - .2.175     Deb-xx (ens21)

##### 10.87.3.xxx/24 (Other Sensors/Equipment)

    .3.0 - .3.31/27  A/V equipment
.10     Tv-01           9C:8C:6E:14:D3:7B   L/R Samsung Electronics Co.,Ltd
.11     Firestick-11    88:71:E5:6B:DA:00   Serial: G070L80663641VH3    Primary Bedroom
.12     Firestick-12    58:A8:E8:6b:DC:15   Serial: G4N2JM0243840PCQ    L/R-C
.13     Firestick-13    AC:63:BE:F2:C2:56   Serial: G070L80870170MHH    Lanai TV
.14     Firestick-14    38:F7:3D:C8:A2:E3   Serial: G070L81473670R0U    Middle Guest Bedroom
.xx  1  Firestick       10:AE:60:15:C5:0F   Serial: 7094191653071FED    CT Lower room
.xx  2  Firestick       38:F7:3D:70:C4:9C   Serial: G070L81473660T7C    PP Guest-1
.xx  5  Firestick       4C:EF:C0:85:92:FE   Serial: G070NR13750713KK    Living Room
.xx  7  FireTv          B8:3D:4E:7B:73:17   Serial: G0V0Q3007167000S    Front Guest Bedroom
.xx  8  Firestick       FC:D7:49:3E:CF:4D   Serial: G071R2093072004S    Marcia's
.xx  9  Firestick       0C:DC:91:EB:EF:BB   Serial: G4N2JM0141671J9F    xx Front
.xx     Firestick-91    xx                  Serial: ee                  Travel Box

    .3.32 - .3.63/27  Alexa Echo Dots
.33     Dot-01          18:74:2E:E2:84:7A   Serial: G090LF10728727VL    PP Office
.34     Dot-02          80:0C:F9:CB:B6:B6   Serial: G6G1ET1420321FPB    Brian's Couch - White Ball w/time
.35     Dot-03          44:00:49:A4:7B:07   Serial: G090LF11833406T5    PP MBR
.36     Dot-04          40:B4:CD:86:CB:0D   Serial: G090L90970720FQ5    04 Garage
.37     Dot-05          B0:FC:0D:C7:F4:E5   Serial: G090LF11809505EJ    05 Garage
.38     Dot-06          20:BE:B8:E5:53:EA   Serial: G8G22H0843720C1G    06 Office
.39     Dot-07          80:FC:0D:45:75:A0   Serial: G090LF11809505KL    07 Garage
.yy     Echo  Offline   50:F5:DA:3B:8A:81   Serial: G090L9096456100V    PP LR
.41     Show-1          20:BE:B8:74:E9:46   Serial: G6G2R4135065002D    Kitchen/Office

    .3.64 - .3.95/27  Services (load Balanced)
.65
.66     revprox-01      00:00:00:00:00:00   Reverse Proxy/28
.67

    .3.96 - .3.127/27  Services (load Balanced) (VIPs)
.97     pi-hole         dns-02
.98
.99
.100    pi-hole-a       dns-01
.101
.127

    .3.128 - .3.159/27  Docker Swarm nodes
.129    dock-m          02:00:00:AA:22:01   vm on proxy-01

    .3.160 - .3.191/27
.180    echo-xx         44:00:49:a4:7b:07   Amazon Technologies Inc.
.181                    4c:ef:c0:85:92:fe   Amazon Technologies Inc.
.184    Pi-07-e         b8:27:eb:39:02:e9   Raspberry Pi Foundation
.186
.187    Cloudkey-01     74:83:c2:1d:26:01   7.140   Ubiquiti Networks Inc.
.190
.191    GDO-01          2C:D2:6B:49:69:E9   7.139   Chamberlain Garage Door Opener

    .3.192 - .3.223/27
.192
.193    Pi-12-e         dc:a6:32:ae:2b:ae   Raspberry Pi Trading Ltd
.194                    18:74:2e:e2:84:7a   Amazon Technologies Inc.
.199    EchoBall-01     80:0c:f9:cb:b6:b6   7.133   (Unknown)
.200    Pi-03-e         b8:27:eb:a0:03:cf   Raspberry Pi Foundation
.201
.202    Pi-08-w         B8:27:EB:EA:F1:C2   Raspberry Pi Foundation
.203    fire-xx         B8:3D:4E:7B:73:17   Guest BR  Shenzhen Cultraview Digital Technology Co.,Ltd Shanghai Branch

    .3.224 - .3.255/27

### 10.87.4.xxx/22  .4.z - .7.z

#### 10.87.4.xxx/23  .4.z - .5.z

##### 10.87.4.xxx/24 (Controllers)

   .4.0 - .4.15  echo equipment
   .4.16 - .4.31  firestick equipment

   .4.32 - .4.47  misc equipment
.33     Adt-01          B8:2C:A0:A0:7D:36   Resideo (ADT panel}

   .4.48 - .4.63  xxx equipment

   .4.64 - .4.127  Outlets equipment
.65     Kasa-03         00:31:92:D9:47:68   Brian's Couch (Unknown)

   .4.128 - .4.191  Light Switch equipment
4.129   fan-129         BC:07:1D:09:40:58   Lanai Bathroom Fan Switch   Tapo S505
4.130   sl1             A8:42:A1:0F:56:56   Shed Light                  Tapo HS200
4.131   lbr-01          F0:09:0D:FE:BD:AF   Lanai Bathroom Light        Tapo TS25
4.132   xxx             BC:07:1D:09:44:0E   Main Bathroom Fan Switch    Tapo S505
4.133   xxx             F0:09:0D:FE:D9:16                               Tapo TS25
4.134   xxx             F0:09:0D:FE:BC:09                               Tapo TS25
4.135   xxx             F0:09:0D:FE:C7:88   Patio Lights                Tapo TS25

   .4.192 - .4.207  xxx equipment
   .4.208 - .4.223  xxx equipment
   .4.224 - .4.239  xxx equipment
   .4.240 - .4.255  xxx equipment

##### 10.87.5.xxx/24

#### 10.87.6.xxx/23  .6.z - .7.z

##### 10.87.6.xxx/24

##### 10.87.7.xxx/24

   .7.0 - .7.127    un Addresses
.1      dns-v           DNS vip
.12     mqtt-v          Mqtt Broker vip
.13     dash-v          Dashboard

   .7.128 - .7.254  DHCP for new devices
.128                    80:0c:f9:cb:b6:b6   Amazon Technologies Inc.
.129
.130                    96:82:35:16:1C:B5
.130                    80:5b:65:17:d6:59   LG Innotek
.131                    fc:d7:49:3e:cf:4d   (Unknown)
.131                    b8:2c:a0:a0:7d:36   Resideo
.132    GDO-01          2c:d2:6b:49:69:e9   FN-LINK TECHNOLOGY LIMITED
.133    sp-41           60:83:E7:05:8E:9B   Tapo Smart Plug P125M #41
.134                    40:b4:cd:86:cb:0d   Amazon Technologies Inc.
.136                    44:00:49:a4:7b:07   Amazon Technologies Inc.
.139    lbr-fan-1       bc:07:1d:09:40:58   (Unknown) Lanai Bathroom Fan switch
.142                    E2:FA:E9:23:3A:C9   (Unknown: locally administered)
.143                    20:be:b8:e5:53:ea   (Unknown)
.144
.145
10.87.7.131     0C:DC:91:EB:EF:BB       (Unknown)
10.87.7.139     BC:07:1D:09:40:58       (Unknown) Lanai Bathroom Fan switch
10.87.7.140     84:A9:3E:5A:0D:BF       Hewlett Packard
10.87.7.142     DC:A6:32:AE:2B:AE       Raspberry Pi Trading Ltd
10.87.7.140     80:1F:02:D3:96:0E       Edimax Technology Co. Ltd. (DUP: 2)
10.87.7.133     2C:D2:6B:49:69:E9       FN-LINK TECHNOLOGY LIMITED
10.87.7.145     F8:77:B8:48:47:06       Samsung Electronics Co.,Ltd

## 10.87.8.xxx/21  .8.z - 15.z

### 10.87.8.xxx/22  .8.z - 11.z

#### 10.87.8.xxx/23  .8.z - 9.z

#### 10.87.8.xxx/24     Pihole network

.1      router?
.2      xxx

#### 10.87.9.xxx/24     Camera VLAN interface

.1      router
.17     ubuntu-06-b     02:00:00:01:06:06       Frigate
.81     Camera-01       EC:71:DB:33:A8:51
.82     Camera-02       EC:71:DB:20:40:E0
.83     Camera-03       EC:71:DB:9B:02:6E
.84     Camera-04       EC:71:DB:20:4D:B0
.85     Camera-05       EC:71:DB:0C:7E:E1
.86     Camera-06       EC:71:DB:EC:C6:56
.101    Doorbell-01     EC:71:DB:11:2B:B1

##### 10.87.10.xxx/24 - Management VLan (10)

## 10.87.16.xxx/21  .16.z - 23.z

### 10.87.16.xxx/22  .16.z - 19.z

#### 10.87.16.xxx/23  .16.z - 17.z

##### 10.87.16.xxx/24 - Trusted-2 (16)

    .16.0 - .16.31  Gateway, Laptops
.1      tpl-rtr-016-01  10:27:F5:E7:79:67
.8      lap-2023-e      38:CA:84:66:33:A1
.9      lap-gar-01-e    84:A9:3E:5A:0D:BF
.10     lap-zbook-e     xx
.11     lap-mar-20-e    xx
.16     lap-2023-w      30:03:C8:13:74:6B
.17     lap-gar-01-w    80:1F:02:D3:96:0E
.18     lap-zbook-w     x
.19     lap-mar-20-w    x

    .16.32  - .16.63  Pi-E
    .16.64  - .16.95  Pi-W
    .16.96  - .16.127 server

    .16.128 - .16.159 Ubuntu ens18
.133    Ubuntu-05       02:00:00:01:05:05

    .16.160 - .16.191 X
    .16.192 - .16.223 X
    .16.224 - .16.255 X

    .17.0   - .17.31  X
    .17.32  - .17.63  X
    .17.64  - .17.95  X
    .17.96  - .17.127 X
    .17.128 - .17.159 X
    .17.160 - .17.191 X
    .17.192 - .17.223 X
    .17.224 - .17.254 X

### 10.87.20.xxx/22 - Secure VLan (20)

    .20.0 - .20.31 Gateway, Misc
.1      tpl-rtr-020-01  10:27:F5:E7:79:67
.12     lap-gar-01-w    80:1F:02:D3:96:0E
.21     laptop-2023     30:03:C8:13:74:6B
.22     lap-gar-01-e    84:A9:3E:5A:0D:BF
.23     Laptop-Zbook    00:28:F8:78:5B:95
.24     Laptop-Marcia
.25     Laptop-Pam
.26     Laptop-Mar-20
.27     Laptop-Pam_work

    .20.32 - .20.63  Pi-E
.33     Pi-01-E         B8:27:EB:ED:90:E9
.34     Pi-02-E         B8:27:EB:E6:41:30
.35     Pi-03-E         B8:27:EB:A0:03:CF
.36     Pi-04-E         E4:5F:01:03:2B:7A
.37     Pi-05-E         B8:27:EB:62:15:78
.38     Pi-06-E         B8:27:EB:9D:D0:67
.39     Pi-07-E         B8:27:EB:39:02:E9
.40     Pi-08-E         B8:27:EB:BF:A4:97
.41     Pi-09-E         DC:A6:32:37:33:BC
.42     Pi-10-E         B8:27:EB:B3:46:6A
#.43     Pi-11-E         B8:27:EB:E0:A4:57
.44     Pi-12-E         DC:A6:32:AE:2B:AE
.45     Pi-13-E         B8:27:EB:19:A3:31
.46     Pi-14-E
.47     Pi-15-E         DC:A6:32:EF:2D:D6
.48     Pi-16-E         E4:5F:01:4C:AB:E8
.49     Pi-17-E         DC:A6:32:BF:D6:92
.50     Pi-18-E
.51     Pi-19-E         B8:27:EB:35:89:31

    .20.64 - .20.95  Pi-W
.65     Pi-01-W         00:0F:54:10:60:F2
.66     Pi-02-W         B8:27:EB:B3:14:65
.67     Pi-03-W         B8:27:EB:F5:56:9A
.68     Pi-04-W         E4:5F:01:03:2B:7C
.69     Pi-05-W
.70     Pi-06-W
.71     Pi-07-W         B8:27:EB:6C:57:BC
.72     Pi-08-W     retired?
.73     Pi-09-W         DC:A6:32:37:33:C0
.74     Pi-10-W         B8:27:EB:E6:13:3F
#.75     Pi-11-W         B8:27:EB:B5:F1:02
.76     Pi-12-W         DC:A6:32:AE:2B:AF
.77     Pi-13-W         B8:27:EB:4C:F6:64
.78     Pi-14-W
.79     Pi-15-W         DC:A6:32:EF:2D:D7
.80     Pi-16-W         E4:5F:01:4C:AB:EA
.81     Pi-17-W
.82     Pi-18-W
.83     Pi-19-W         B8:27:EB:60:DC:64

    .20.96 - .20.127  Ubuntu ens18
.97     Ubuntu-01-a     02:00:00:01:05:01
.98     Ubuntu-02-a     02:00:00:01:05:02
.99     Ubuntu-03-a     02:00:00:01:05:03
.100    Ubuntu-04-a     02:00:00:01:05:04
.101    Ubuntu-05-a     02:00:00:01:05:05
.102    Ubuntu-06-a     02:00:00:01:05:06

    .20.128 - .20.159  Ubuntu ens19
.129    Ubuntu-01-b     02:00:00:01:06:01
.130    Ubuntu-02-b     02:00:00:01:06:02
.131    Ubuntu-03-b
.132    Ubuntu-04-b
.133    Ubuntu-05-b
.134    Ubuntu-06-b     02:00:00:01:06:06

    .20.160 - .20.191  Ubuntu end20
.161    Ubuntu-01-c     02:00:00:01:07:01
.162    Ubuntu-02-c     02:00:00:01:07:02
.163    Ubuntu-03-c
.164    Ubuntu-04-c
.165    Ubuntu-05-c
.166    Ubuntu-06-c     02:00:00:01:07:06

    .20.192 - .20.223  Ubuntu ens21
.193    Ubuntu-01-d     02:00:00:01:08:01
.194    Ubuntu-02-d     02:00:00:01:08:02
.195    Ubuntu-03-d
.196    Ubuntu-04-d
.197    Ubuntu-05-d
.198    Ubuntu-06-d     02:00:00:01:08:06

    .20.224 - .20.255

### 10.87.21.xxx/22 - Secure VLan (20)

    .21.0 - .21.15  Reserved

    .21.16 - .21.31  Deb-xx ens18
.17    Deb-01-a         02:00:00:01:09:01
.18    Deb-02           02:00:00:01:09:02
.19    Deb-03           02:00:00:01:09:03

    .21.32 - .21.47  Deb-xx ens19
.33    Deb-01           02:00:00:01:0A:01

    .21.48-63 Deb-xx ens20
.49    Deb-01           02:00:00:01:0B:01

    .21.64-79 Deb-xx ens21
.65    Deb-01           02:00:00:01:0C:01

    .21.80-95
.81     ts-01           xx

    .21.96-111

    .21.112-127

    .21.128-255 Reserved

### 10.87.22.xxx/22 - Secure VLan (20)

    .22.0-15 Reserved

    .22.16-31 Ubuntu-Serv ens18
.17     Ubuntu-Serv-01  02:00:00:AA:01:01
.18     Ubuntu-Serv-02  02:00:00:AA:02:01
.19     Ubuntu-Serv-03  02:00:00:AA:03:01
.20     Ubuntu-Serv-04  02:00:00:AA:04:01

    .32-.255 Reserved

### 10.87.23.xxx/22 - Secure VLan (20)

.0-15 Reserved

.128-.255   DHCP

## 10.87.24.xxx/21  .24.z - 31.z

### 10.87.30.xxx/24 - Guest

.1      tpl-rtr-030-01  10:27:F5:E7:79:67
.100-.254   DHCP

## 10.87.32.z/21  - .32.z - 39.z

### 10.87.32.xxx/24

#### 10.87.32.0/27

.1      tpl-rtr-32-01

#### 10.87.32.32/27

.32     km-01
.33     km-02
.34     km-03

#### 10.87.32.64/27

.64     kw-01
.65     kw-02
.66     kw-03

### 10.87.33.xxx/24

### 10.87.34.xxx/24

### 10.87.35.xxx/24

### 10.87.36.xxx/24

### 10.87.37.xxx/24

### 10.87.38 xxx/24

### 10.87.39.xxx/24

## 10.87.40.xxx/21  .40.z - 47.z

### 10.87.40.xxx/24 - IoT

    .40.0 - .40.9  Gateway, Misc.
.1      tpl-rtr-040-01  10:27:F5:E7:79:67

    .40.10 - .40.29  misc
.11     Rain Bird       4C:A1:61:00:30:E5   1.105
.15     Shelly-01       8C:AA:B5:6D:E2:49   1.110
.xx18   HubSmartThings  28:6D:97:A3:3A:54   SAMJIN Co., Ltd. (Samsung hub)

    .40.30 - .40.39  Echos
.30     Amazon          44:00:49:a4:7b:07   Serial: G090LF11833406T5    3.183  Principal Bed Room
.31     Dot-02          80:0C:F9:CB:B6:B6   Serial: G6G1ET1420321FPB    Living Room White Ball w/time
.32     Echo            18:74:2E:E2:84:7A   Serial: G090LF10728727VL    Office
.33     Echo

    .40.40 - .40.49  Firestick
.40     Firestick       4C:EF:C0:85:92:FE   Serial: G070NR13750713KK    Living Room
.41     Firestick       88:71:E5:6B:DA:00   Serial: G070L80663641VH3    Principal Bedroom
.43     Firestick       B8:3D:4E:7B:73:17   Serial: G0V0Q3007167000S    Guest Bedroom
.44     Firestick                           Serial:                     Pam Bedroom
.xx     Amazon          44:00:49:a4:7b:07   1.118   Amazon Technologies Inc.

    .40.50 - .40.69  Entertainment devices
.50     tv-01           9C:8C:6E:14:D3:7B   L/R TV
.51     onkyo-01        00:09:B0:DD:21:73

    .40.70 - .40.99  ?

    .40.100 - .40.199  ?

    .40.200 - .40.255  DHCP

### 10.87.41.xxx/24 - IoT-N

    .41.0 - .41.9  Gateway, Misc.
.1      tpl-rtr-041-01  10:27:F5:E7:79:67

## 10.87.48.xxx/21  .48.z - 55.z

### 10.87.50.xxx/24 - Cameras

    .50.0 - .50.9  Gateway, Misc.
.1      tpl-rtr-050-01  10:27:F5:E7:79:67

    .50.10 - .50.29  Cameras
.11     Camera-01       EC:71:DB:33:A8:51
.12     Camera-02       EC:71:DB:20:40:E0
.13     Camera-03       EC:71:DB:9B:02:6E
.14     Camera-04       EC:71:DB:20:4D:B0
.15     Camera-05       EC:71:DB:0C:7E:E1
.16     Camera-06       EC:71:DB:EC:C6:56
.41     Doorbell-01     EC:71:DB:11:2B:B1
.71     Ubuntu-01
.72     Ubuntu-02
.73     Ubuntu-03
.76     ubuntu-06-b     02:00:00:01:06:06       ens19 for I-Spy DVR

    .50.100 - .50.255 DHCP

## 10.87.56.xxx/21  .56.z - 63.z

### 10.87.60.xxx/24 - Public

    .60.0 - .60.9  Gateway, Misc.
.1      tpl-rtr-060-01  10:27:F5:E7:79:67

    .60.10 - .60.199  unassigned

    .60.200 - .60.255  DHCP

## 10.87.64.xxx/21  .64.z - 71.z

### 10.87.70.xxx/24 - Services

    .70.0-9 Gateway, Misc.
.1      tpl-rtr-070-01  10:27:F5:E7:79:67

    .70.10-99 Services
.10     FreeRadius
.11     pihole
.12     Mqtt

    .70.100-199 unassigned
.111    pi-hole-01
.112    pi-hole-02
.121    mqtt-01
.122    mqtt-02

    .70.200-254 DHCP

## 10.87.72.xxx/21  .72.z - 79.z

## 10.87.80.xxx/21  .80.z - 87.z

### 10.87.80.xxx/24 - DMZ

    .80.0-9 Gateway, Misc.
.1      tpl-rtr-080-01  10:27:F5:E7:79:67

    .80.10-199 unassigned

    .80.200-254 DHCP

## 10.87.88.xxx/21  .88.z - 95.z

### 10.87.90.xxx/24 - Printers

    .90.0-9 Gateway, Misc.
.1      tpl-rtr-090-01  10:27:F5:E7:79:67

    .90.10-199 unassigned

    .90.200-254 DHCP

## 10.87.96.xxx/21  .96.z - 103.z

### 10.87.100.xxx/24 - Printers

    .100.0 - .100.9  Gateway, Misc.
.1      tpl-rtr-100-01  10:27:F5:E7:79:67

    .100.10-199 unassigned

    .100.200-254 DHCP

## 10.87.104.xxx/21  .104.z - 111.z

## 10.87.112.xxx/21  .112.z - 119.z

## 10.87.120.xxx/21  .120.z - 127.z

## 10.87.128.xxx/21  .128.z - 135.z

## 10.87.128.xxx/17

## References

* [IPv6](./3-IPv6Addresses.md)
