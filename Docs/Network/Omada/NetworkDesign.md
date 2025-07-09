# Network Design

[Back](index.md)

This is to document the Omada TP-Link Network design.

The network consists of several parts.
The heart of the design is the controller, in my case an OC-200, where the entire network is set up.
Next come the switches with VLans and POE.
Adding Wi-Fi to the network via several Access Points (AP).
An obsolete gateway is also used for a DHCP server.

## Controller (Hardware OC-200)

### Set Up the Omada Hardware Controller

Omada Hardware Controllers, such as OC200 and OC300, are dedicated management devices pre-installed with the Omada Software Controller.
Simply purchase the device, and the built-in Software Controller is ready to use.

The Omada Hardware Controller can be set up using either the Omada app or a Web browser.
Once the initial setup is complete, you have the flexibility to configure and manage your Omada devices through your preferred choice of either the app or browser.

### Using a Web Browser

Refer to the following setup video for setting up the Omada Hardware Controller (OC200 is used as an example) via a web browser locally and remotely.

How to configure Omada Hardware Controller via a Web Browser

Setup Overview

1. Connect the Omada Hardware Controller to your network.
2. Connect a laptop to the same subnet as your Omada Hardware Controller.
3. Add the Omada Hardware Controller via local access or via cloud access.
4. Complete the Omada Setup Wizard to set up your controller.
5. Launch the controller to adopt and manage your Omada devices.

## Gateway / Router

Adding a Second Site and Gateway in Omada 5.15

1. Creating a New Site

    * Access the Controller: Log into your Omada Controller.
    * Navigate to Sites: Go to the "Sites" section in the dashboard.
    * Add New Site: Click on the option to create a new site.
        You will need to provide a name and configure the settings for this site.

2. Adding a Second Gateway

    * Adopt the Gateway: Once the new site is created, you can add a second gateway.
    * Connect the Gateway: Ensure the new gateway is connected to your network.
    * Configure the Gateway: Log into the gateway's local interface and set it to connect to the new site.
    * Adoption Process: In the Omada Controller, go to the "Devices" section.
        The new gateway should appear as "Pending."
        Click to adopt it into the new site.

3. Important Considerations

    * Single Router per Site: Each site in Omada can only have one router.
    * If you need multiple routers, they must be in separate sites.

4. Site Management: Use the Site & Device Templates feature to manage settings across multiple sites efficiently.

5. VPN Configuration: If you want to connect the two sites, consider setting up VPN tunnels for secure communication between them.

By following these steps, you can successfully add a second site and gateway in Omada 5.15.
