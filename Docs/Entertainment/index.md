# Entertainment

[Back](../index.md)

TV
Music

The pink poppy house has an entertainment cabinet under the Wet Bar in the Living Room area.
The house was built with in-ceiling speakers (7.1).
I added Ethernet wiring and a switch to the cabinet.
I added Wiring to the large TV set and an Onkyo Receiver/Amplifier also.
Then I placed a Raspberry Pi 3B computer in the cabinet and connected it to the Amp.

The Synology NAS may be running several media server processes.

In order to play music we will need two things, a mpd server and one or more mpd clients.
The server will use the /NAS/Music nfs volume as the source of the music.
The clients will run on laptops or cell phones and control what the mpd plays.

MPD (music player daemon) is an audio player that has a server-client architecture.
It plays audio files, organizes playlists and maintains a music database, all while using very few resources.
In order to interface with it, a separate client is needed.

## Music

### Music Servers

#### Music Player Daemon (MPD)

The Music Player Daemon (MPD) access the Music Storage and plays the Music.
This means that the MPD must run on a device that is electrically attached to the audio playback system.
Currently this playback system is an Onkyo Receiver in the LivingRoom Entertainment cabinet.

Also, the computer running the MPD is pi-07.

MPD has no User interface, it is controlled by client software that may be located anywhere in the network.

MPD runs in the background playing music from its playlist.
Client programs communicate with MPD to manipulate playback, the playlist, and the database.

### Music Controllers

### Music Libraries

### Music Librarians

MusicBrainz - Picard is running on Brian's Laptop.
