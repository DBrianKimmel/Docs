# VLANs on Omada equipment

[Back](index.md)

## Vlans

The pinkpoppy network is broken down into the following vlans.

*       used                10.87.0.0/19  = 32 /24s
* 1     Admin               10.87.0.0/21        Default vlan
* 8     Guest               10.87.8.0/24
* 9     Cameras             10.87.9.0/24

* 10    Management          10.87.10.0/24       Manages the network
* 11    Secure (Trusted)    10.87.11.0/24       Secure Internal servers, workstations, laptops
* 12                        10.87.10.0/24
* 13    IOT                 10.87.13.0/24       IOT - Internet only
* 14    x                   10.87.14.0/24
* 15    x                   10.87.15.0/24

When creating the VLAN first you must name that vlan.

Next, you must select the purpose of the vlan which will set up either a layer 2 or 3 vlan.
If you select interface, then you must select which port of the router that will be used for the vlan traffic.
When the interface is selected, a Layer 3 interface will be generated for the VLAN, and you will need to select all the router ports included in the VLAN.

When VLAN is selected, a Layer 2 interface will be generated for the VLAN, and all LAN ports of the gateway will be added to the VLAN, and you do not need to manually select the ports included in the VLAN.
Note that it is not common for the gateway to use a pure Layer 2 VLAN.

In this scenario, the router, switches, and EAPs can be managed by Omada SDN Controller.
After connecting and adding devices, launch the management page and follow the steps below to configure Management VLAN.

1. Go to Settings > Wired Networks > LAN Networks and click Create New LAN to create a network (named MGMT VLAN with VLAN ID 15 in this example) as Interface.
    Click the box of associated LAN interface (LAN1), enable DHCP Server, and fill the DHCP range to assign IP addresses to devices in this network.
    After being created, a profile with the same name will be added automatically, and its PVID is 15.
2. Go to Devices, click switch A to open the sidebar, and go to Ports.
    Click the edit icon of an idle port (port 4 in this example) and select a profile whose PVID is 15.
3. Go to Devices and add the devices to MGMT VLAN (VLAN 15).
    You can configure the devices in batches and the steps for switches and EAPs are similar.
    Take the switch as an example.
    Click the Gateway/Switches tab, and then Batch Config to select the switches to be configured, and click Edit Selected to open the Properties window.
    Go to Config > Services, enable Management VLAN, and configure the VLAN as MGMT VLAN (VLAN 15).
    **NOTE: Set a DHCP address reservation in the management VLAN for the controller making certain to note that the Network must select the management VLAN.**
    **Also, enable Auto Refresh IP to ensure that the controller can obtain the corresponding IP address.**
4. Reconnect the controller to switch A through port 4 (the idle port configured in step 2).
    **Note: Given the Omada Gateway does not support changing the management VLAN temporarily, we will use Omada Discovery Utility to inform the Omada gateway of the new IP address of the Omada Controller.**
5. Use another PC connecting to Omada gateway directly to download and install Omada Discovery Utility via this link.
    Run Omada Discovery Utility, select the Omada gateway and click Batch Setting.
    Fill in the Controller Hostname/IP with IP address of Omada Controller and the Username/Password of the Omada gateway.
    At last, click Apply. Given the Omada gateway had been adopted by Omada Controller before, you can find the username/password in Omada Controller Settings > Site > Devices Account.
    After configuration, the switches and EAPs will be in the management VLAN (VLAN 15) with new-assigned IP addresses.
    The controller can manage and monitor the devices in the separated management VLAN.
    **Note: We suggest you to set ACL to prevent devices in other networks from accessing the devices in management VLAN, which improves the network security.**

LAN Interfaces will reflect the physical of the VLAN.
In this guide, we use ER605, and the switch SG2210MP is connected to the WAN/LAN1(number two physically).
Be sure you select the port correctly.
If you did not select this port, VLAN 10 will not be available for the SG2210MP in this setup, which means you don't have this IP address assigned.

### Camera Vlan

Cameras are connected to the server that is acting as a NVCR.
They can also be connected to the home-assistant server to allow camera feeds on the dashboards.
Cameras are rarely updated so they do not need internet access.

## Trunks

Trunks are used to allow the various routers to send traffic to each other.


## References

* [1](https://community.tp-link.com/en/business/forum/topic/747688) How to Configure VLAN on Omada Easy Managed Switch in Controller Mode
* [2](https://www.tp-link.com/us/support/faq/2814/) How to configure Management VLAN in Omada SDN Controller (4.4.4 or above)
