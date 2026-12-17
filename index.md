# MSFS VFR Bridge Privacy Policy

This policy covers the Microsoft Edge extension and its Windows companion. The software is intended for flight simulation. You choose the position source and which supported maps to open.

## Position and connections

Windows Bridge reads simulator position, timing, aircraft, fuel and movement data through SimConnect. On Windows, Edge communicates with the local companion through Native Messaging. Optional Android access uses HTTP on the selected private network interface, port 8765. This traffic is unencrypted. Use a trusted network, avoid exposing this port to the internet and disable Android access in Bridge when you no longer need it. The companion temporarily buffers track samples and joystick events for reconnection. It does not provide permanent cloud backup.

If you select Device GPS, the browser may ask for location permission. You can revoke it in browser settings. Optional QR pairing decodes camera images locally and saves the connection address. You may enter the address manually instead. The extension does not upload camera frames.

## Data on your devices

The extension stores settings, the local connection address, imported flight plans, aircraft performance values, chart settings, flight logs and timer history in the browser. The timer keeps up to ten previous flights per device, including recorded track and marked positions, times, available crossing telemetry and approximate place names. Changing the visible trail length does not shorten saved tracks. You can delete points, clear timer history, reset the current recording and remove a saved route using the corresponding controls. Exported CSV and TXT files remain where you saved them until you delete them.

The Windows companion saves settings such as the selected network interface and joystick assignment locally. Removing the browser extension does not remove Windows settings or exported files. The optional Android screen-on feature requests a screen wake lock during recording on a visible supported page. The operating system or browser may release it.

## External requests

The developer does not operate a central flight history service. Requests to other providers include normal network information such as the IP address. Features involving the current position may use simulated coordinates or the selected device position. Each provider processes requests under its own terms.

- [Microsoft Flight Planner](https://planner.flightsimulator.com/), [AirQuest](https://v3.airquest.cz/) and [LPS SR](https://gis.lps.sk/vfrm/) supply the maps. Following or centring on a location can cause the map provider to load that area. The extension reads the requested AirQuest route using the existing site session where necessary. It does not collect account passwords. AirQuest also receives airport identifiers, search bounds around a location and airspace area requests. LPS supplies published documents for optional circuit checks.
- [Open-Meteo](https://open-meteo.com/) receives route samples for terrain and forecast requests. Direct-to terrain samples can include the aircraft position and destination. [Aviation Weather Center](https://aviationweather.gov/) receives station codes or a local search area for weather reports.
- GitHub hosts public data files. Runway lookup requests use an airport code prefix. Place lookups for marked crossings request a 2° by 2° area and sometimes neighbouring areas near a boundary. This reveals an approximate region. The closest place is selected locally. These data requests omit exact crossing coordinates and account credentials. Runway files are cached for seven days. Up to twelve place files are cached with a 30-day refresh interval and may be reused offline. [GitHub privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement)
- Place names use [GeoNames](https://www.geonames.org/export/) populated-place extracts, filtered and grouped geographically under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Runway files use public-domain [OurAirports](https://ourairports.com/data/) data.

The developer does not sell personal data or use it for advertising or credit decisions.

## Contact

Contact the developer through the [Flightsim.to project listing](https://flightsim.to/addon/119118/msfs-vfr-bridge-live-aircraft-tracking-for-msfs-2024).
