# Omada

[Back](../index.md)

This section is all about the setup of the TP-Link Omada network gear.

The Omada SDN control was originally software in a docker container running on some virtual server.

Since 2022-08-x it has been running on a OC-200 controller device that is located in Rack-03 in the garage.
Also the router is ER-605.

On 2025-07-08 I will upgrade the router to a ER-707-M2.

Internet traffic will come in over the wire or, perhaps in the future, the fiber to a modem.
From the modem it will then go to the wan port(s) on the router.
The router does its routing to and the traffic flows to one or more of the LAN ports from where it goes to the switches.

# Discovery

On proxy-01  run

```bash
/```

the address is the controllers address 10.87.0.2 and the username and password are the default admin/admin.

Once this is done, the device should show a status of "pending".

## Controller

While the controller is not in the traffic flow, it does set up and control the router and switches.

## Router

The router is basically a Layer 3 device.
That is it works at the IP leven and moves packets from port to another according to its routing rules.
The [routing rules](#) are created in the xxx section of the controller.

The router also serves as A [DHCP server](#dhcp).

## Switches

### DHCP

1. Select PinkPoppy
2. Select Devices
3. Click on the desired switch and select configure on the switch details popup.

#### DHCP Options

* 12 The DHCP Client Option 12 feature specifies the hostname of the client
