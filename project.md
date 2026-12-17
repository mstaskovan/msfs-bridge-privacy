# MSFS VFR Bridge

Follow your Microsoft Flight Simulator 2024 aircraft in Microsoft Edge. Use a second monitor or an Android tablet to check a route, inspect an alternate airport and review the flight after landing.

**For flight simulation only.** Terrain samples, weather, runway suggestions, circuit overlays and fuel estimates are approximate. Never use them for real-world navigation.

## Install

1. Install [MSFS VFR Bridge from Microsoft Edge Add-ons](https://microsoftedge.microsoft.com/addons/detail/gbjojhhojigjgcpblahphmlliiibmjec) on each device. The new features below require extension 0.8.0.
2. On the simulator PC, [download Windows Bridge 0.6.0](https://github.com/mstaskovan/msfs-bridge-privacy/releases/download/0.6.0/MSFS-VFR-Bridge-Windows-Installer-0.6.0.zip). Extract the entire ZIP and run `Windows\Install-Windows.cmd` from normal File Explorer. The installer checks for Microsoft .NET 8 Desktop Runtime x64. Run Bridge and Edge under the same standard Windows account.
3. Start MSFS VFR Bridge from Start. To check the connection, enable **Test flight without simulator**, open [AirQuest](https://v3.airquest.cz/map) and enable Live position. Refresh maps that were open during installation. Disable test mode before flying in MSFS.
4. For Android, enable **Android over Wi-Fi** in Bridge on a trusted private network. In the extension scan the QR code or enter the address shown on the PC. Keep the map visible during recording. Android users can enable **Keep screen on during flight**. Recovery after device sleep may be incomplete.

## Choose a map

- [Microsoft Flight Planner](https://planner.flightsimulator.com/) supports the moving aircraft, supported georeferenced charts and the timer. Microsoft sign-in may be required.
- [AirQuest 3](https://v3.airquest.cz/map) supports nearby airports and direct-to on the standalone map. Open a route map to use the flight log and interactive profile. Private routes require your AirQuest session.
- [LPS SR VFR Manual](https://gis.lps.sk/vfrm/) adds Slovak VFR points and airport documents. You can also display an AirQuest route on LPS.

## During the flight

Open the Bridge menu on the map. Find nearby airports, check available METAR reports and estimate remaining fuel after the configured reserve. Select a temporary direct-to destination without deleting your plan. Runway axes and circuit overlays require suitable coordinates. Different runway identifiers are shown together when a unique match is found. If data are unavailable or ambiguous, the axis may be omitted.

Use aircraft performance values or import a Little Navmap .lnmperf file. The planned route profile displays terrain, airspace and estimated climb and descent points. Wind and surface observations may differ from simulator weather.

## After landing

The timer keeps touch-and-go circuits in one flight and uses the last touchdown when a full stop is detected. Mark crossings on screen, with a configured shortcut or with a joystick button assigned in Bridge. Review up to ten saved flights, select a crossing to centre the map and export crossings or a track as CSV or TXT. A short visible trail does not reduce the recorded track.

## Data and support

Place names are approximate nearest settlements within 5 km, derived from [GeoNames](https://www.geonames.org/export/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Additional runway geometry comes from [OurAirports](https://ourairports.com/data/). See the [privacy policy](https://mstaskovan.github.io/msfs-bridge-privacy/) and [Flightsim.to support page](https://flightsim.to/addon/119118/msfs-vfr-bridge-live-aircraft-tracking-for-msfs-2024).
