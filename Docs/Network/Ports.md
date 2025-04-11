# Ports

[Back](index.md)

This is located in Containers->docs->Network->Ports.md

The network for docker containers is defined within the Pi-Hole docker_compose file.
It is called "container_net".
The network is 172.16.20.0 with the gateway(.1) being somewhere.

Native Ports

* 1880  NodeRed
* 1883  Mqtt
* 1884  Mqtt
* 5000  Local Docker Registry
* 5432  PostgreSql
* 8091  Z-wave
* 8123  Home Assistant
* 9000  Portainer
* 9001  Portainer Agent

HTTP

* 2003  XX ZwaveJs
* 2004  XX HomeAssistant
* 2006  Node Red
* 2007  Registry-ui (5000) - Local Docker image registry
* 2008  Cura
* 2009  XX EspHome (6052)
* 2010  Grafana
* 2011  MkDocs
* 2013  Website
* 2014  XX Zigpy
* 2016  Nagios
* 2017  WordPress
* 2018  Swag
* 2019  Traefik Reverse Proxy
* 2020  Nginx Reverse Proxy
* 2021  Jump Dashboard
* 2023  bind9
* 2024  drawio
* 2026  OmadaApp
* 2027  NextCloud
* 2028
* 2029

* 12000     Dashy
* 12001     Dashy-01
* 12002     Homepage-01

* 12010     Pi-Hole

* 12020     Syncthing
*
* 12030     HomeAssistant
* 12031     ZwaveJs
* 12032     Zigbee
* 12033     Zigbee
* 12034     EspHome (6052)

* 12040     Zabbix
* 12041     Zabbix-01
* 12042     Zabbix-02
* 12043     Zabbix-03

* 12050     Postgres
* 12051     Postgres-01
* 12052     Postgres-02
* 12053     Postgres-03

* 12060     Nut
* 12061     Nut-01

* 12070     NetAlertX

* 12080     Traefik

* 12100     Portainer

* 12120     Cameras
* 12121     Frigate

* 12140     Cameras

* 12160     Netbox

* 12180     Headscale Web
* 12181     Headscale Webs

* 12200     Gitlab

* 12210     Guacamole

* 12220     Ansible

* 12240     Wireguard

* 12250     Octoprint
* 12260     OrcaSlicer http
* 12261     OrcaSlicer https
* 12270     FreeCAD

* 12300     Music Player

HTTPS

* 2100  Heimdall Dashboard
* 2105  Pi-Hole
* 2114  Zigbee
* 2115  Omada
* 2118  Swag
* 2121  Reverse Proxy

Other
