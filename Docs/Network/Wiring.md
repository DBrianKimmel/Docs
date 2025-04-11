# Wiring

[Back](index.md)

This documentation has started a little late in the game.
Much ad hock wiring has been done over the years and now I am trying to clear up the mess.

Since the house (PinkPoppy) is kinda open floor plan,the room definitions might be a little hazy.
Also, some of the rooms have kind of arbitrary names (Office and music room comes to mind).

## Nomenclature

### Pulled Cables

Since wires have two ends and run between two points, it seems prudent to allow them to be named by their endpoints.
An Ethernet cable running between the office closet and the garage can be called either oc1-g2-1 or g2-oc1-1.
In fact the ends may have different, but equivalent, markings at each end.
Each end will be terminated in a Keystone jack in either a wall panel (0-6) or a patch panel (7-24).

Patch panels shall be known as pp-xx.

Wall plates shall be known as wp-xx with the room nomenclature prefixed.

### Patch Cables

Patch cables are short, flexible, Cat-6 connectors.
They are numbered by their length in decimeters and a 3 digit serial number.
Each cable should be labeled about 2-4 cm from the connector on both ends.

    1 foot = 03-001
    2 feet = 06-001
    3 feet = 09-001
    4 feet = 12-002
    5 feet = 15-001
    6 feet = 18-001
    7 feet = 21-002
    8 feet = 24-001

## Rooms

### Coat Closet 'CC'

* cc-ow-1       cat 5   feed from office
* cc-ec-1       cat 5   feed to entertainment cabinet
* cc-f-1        cat 5   Ap-11

### Entertainment Cabinet 'EC'

* cc-ec-1

### Foyer 'F'

### Garage 'G'

### Lanai 'Ln'

### Laundry 'Ly'

### Living Room 'Lr'

### Office 'O'

What we call the office is/was a bedroom in the SouthWest corner of the house.
The closet became the first data center in the house.
At first a single Ethernet wall outlet sufficed for all the wiring in the house.
Then the closet started filling up with Raspberry Pi computers.
Next A DIN rail was installed and the computers moved to it.
Then we started adding surveillance cameras and selected POE cameras as the WiFi was getting overloaded.

So, we put a section of two inch conduit thru the ceiling and into the attic where all the wires were run.
This is now known as OC1.

OC1-G2-01       Spectrum-Cable-Modem        pp-

### Shed 'S'

## Equipment

### Racks

* Rack-01   Office Closet   MiniRack
* Rack-02   Garage          Mini-
* Rack-03   Garage          22U Half Rack
