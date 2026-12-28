# US National Park Conditions Board

**Live page: https://minhlong94.github.io/National-Park-Status/**

Feedback: https://forms.gle/B73GLTbAME3KaJsU8

This page shows the current conditions of all 64 U.S. national parks, including Chiricahua (Arizona), which became a national park in 2026. The list sorts the parks by 2025 recreation visits.

## What the page shows

- **Park status map**: a US map with a dot for each park (American Samoa and the Virgin Islands in small boxes). Red: the park is closed. Purple: a major road is closed (also for the season). Yellow: a seasonal closure now (for example a campground or visitor center). Green: none of these. Put the pointer on a dot (or tap it) to see the reasons. Click it to open the park in the table.
- **Status of each park**: open, partial closures or closed. The status comes from official NPS alerts. Put the pointer on the status to see the names of the closures.
- **Number of alerts** for roads, trails, facilities and other subjects. Click a park row to see all its alerts and a 7-day forecast (the days are side by side; on a narrow screen, swipe the row). Each alert shows its headline. Click the headline to read the text. The heading of each section shows the number of closures. **Show all alert details** opens all alerts of the park. The closure history is at the end of the park details.
- **Past snow**: the snow of the last 7 days and the snow on the ground now show with the current weather. The park details show the snow of today, yesterday, the last 7 days and the last 30 days.
- **Pinned parks**: click the pin under the park number to keep a park at the top of the table. The pins stay in your browser only (local storage), not on a server.
- **Search and state menu**: search by park name, NPS code, state code or state name. A state code ("CA") or a state name ("California") shows only the parks in that state. The **State** menu shows the parks of one state.
- **Units buttons**: show all values in imperial units (°F, inches, mph, miles, feet) or metric units (°C, mm, cm, km/h, km, m). Use "Custom" to select the unit of each quantity: temperature (°F, °C), wind speed (mph, km/h, m/s, knots), rain (inches, mm), snow (inches, cm), visibility (miles, km), distance (miles, km), elevation and depth (feet, meters). The browser saves your choice.
- **Current weather and the forecast for today.** Icons show the weather (☀️ clear, ⛅ partly cloudy, 🌧️ rain, 🌨️ snow, ⛈️ thunderstorm, and more). Put the pointer on an icon to see its name. The page also shows the active warnings from the National Weather Service.
- **Seasonal road history**: the opening and closing dates for Tioga Road, Glacier Point Road, Mariposa Grove Road, Going-to-the-Sun Road and Trail Ridge Road. The page shows only the last 10 years, with the newest year first. A red dashed line on the chart shows the usual closing date: the park rule if there is one (Going-to-the-Sun Road: the third Monday of October), or else the average of the closing dates. The "Road dates" tabs show the planned opening and closing dates of this year for each road section of Yellowstone and Grand Teton, as a calendar. The weekly seasonal workflow reads these dates from the park pages.
- **Visits and climate by month**: click a park to see four charts with the same months:
  - recreation visits in each month of the last 3 calendar years, with one color for each year
  - the average daily low and high temperature
  - the average monthly rain
  - the average monthly snow

  Each month of the visits chart shows the value of its highest column. The temperature, rain and snow charts show the value of each month on the columns. Put the pointer on a month to see all the values for that month. A table shows the same values.
- **Fall color**: the usual dates when the leaves change, from satellite data, and reports of colored leaves near the park in this season.
- **Best time to visit**: short banners under each park name. "Best:" shows the best months, from the weather, the number of visitors, rain and snow. The visitors are a balance: a month with very few visitors scores low (there is usually a reason), the busiest months score a little lower (crowds), and the months between them score best. "Fall:" shows the best months for fall color. A star shows when now is a good time. The filter shows the parks that are best to visit this month, or in the months you select.
- **Fall color map**: a map of the parks with their usual fall color on a date. Move the date slider to see the fall color move across the country. Click a park to open it in the table.
- **Road conditions (Capitol Reef, Sequoia and Kings Canyon)**: the road condition tables that the parks post on their conditions page, for each district (for example Closed, 2WD, likely impassable). A workflow reads them every 6 hours. A closed or impassable road counts as a road closure.
- **Flash flood potential**: for Arches, Bryce Canyon, Canyonlands, Capitol Reef and Zion, the official NWS Salt Lake City Flash Flood Potential Rating (Not expected, Possible, Probable, Expected) for the days that it covers (the NWS gives it only in the flash flood season, about May to October), and the estimate of the page for the other forecast days. All parks show a rating for each of the 3 forecast days. For the other parks, an estimate by the page from the NWS flood alerts and the forecast rain and thunderstorms. The page labels it as an estimate.
- **Zion, the Narrows upstream**: Zion also shows the 7-day forecast and the NWS alerts for a point upstream on the North Fork of the Virgin River. Rain there can cause flash floods in the Narrows. The flash flood estimate and the storm badge use this point too.
- **Road map**: each park has an interactive map with the NPS Park Tiles (OpenStreetMap tiles if the NPS tiles do not load). The roads that are closed now are red, and the roads with delays are orange. For some parks (for example Mount Rainier, Crater Lake, Great Smoky Mountains), the NPS road events show the exact closed part of the road and its dates. It is an overview only, with a link to the NPS road status page. Map data © OpenStreetMap contributors.
- **Storms and heavy snow**: the 7-day forecast marks the days with heavy rain, thunderstorms, strong wind gusts, freezing rain or heavy snow, from the forecast amounts. Orange means take care. Red means danger. The park row shows a badge with the strongest day, for example "Storm Sat". The **Storm or heavy snow** filter shows only these parks.
- **Flood alerts**: the page finds the NWS alerts for the whole park area, not only for one point. A flash flood warning shows in red under the park status, and a flood watch or advisory shows in orange. The **Flood alerts** filter shows only the parks with a flood alert. The park details show the alert text first.
- **Live road status (Glacier)**: the closed and partly closed roads and the roads with construction, from the park road map. The status tooltip in the park row has the names of the closed roads, and the seasonal road history shows the status of Going-to-the-Sun Road now, and its usual plan: fully open until the third Monday of October. The NPS alerts do not always include these closures. The closed roads are added to the Roads count. Other parks do not publish this data now.
- **Road work pages**: a link to the road construction and project work page of the park, if the park has one.
- **Nearby airports**: 2 to 4 airports with scheduled flights near each park, with the IATA code and the straight-line distance.
- **Campgrounds, visitor centers and seasonal closures**: a separate section after the seasonal road history. The park list is in alphabetical order. It also shows the seasonal closures of areas and trails (for example wildlife closures and bear management areas) that the parks post on their pages and in the Superintendent's Compendium, and a link to the compendium of each park. Select a park to see a calendar of the next 12 months: one row for each campground and visitor center, green when open and gray when closed for the season, with a line for today. The data comes from NPS. For Yosemite, a second calendar shows the usual open dates of each campground and trail in the last 10 years. The park details have a link to this section.
- **Closure history**: the major full and partial closures from the last 5 years. The list also shows shutdowns of all parks.

The table shows 10 parks on each page. The first page shows the 10 most visited parks.

The page saves the last park statuses, live road status, weather and warnings in your browser. When you open the page again, it shows the saved data and the time of that data. If the data is older than 6 hours, the time is red. Click **Refresh data** to get new data. On your first visit, the page gets the data one time. The monthly data and the fall color data are stored in files and do not refresh with this button.

## Visitor count

The page counts visits with [GoatCounter](https://www.goatcounter.com/) (dashboard: https://vankon9000.goatcounter.com). GoatCounter uses no cookies and keeps no personal data. It counts unique visitors without tracking them across sites.

## Google Search

`google047122189693f901.html` verifies the site in Google Search Console. Do not remove it. `sitemap.xml` lists the page for search engines.

## Data sources

| Data | Source |
| --- | --- |
| Park alerts and closures | [NPS API](https://www.nps.gov/subjects/developer/) (`developer.nps.gov`) |
| Current weather and forecast | [National Weather Service](https://www.weather.gov/documentation/services-web-api) only: the forecast text of each 12-hour period (`api.weather.gov/gridpoints/…/forecast`) and the forecast grid (`api.weather.gov/gridpoints`). The grid cell of each park is in `data/nws-grid.js` (made by `scripts/build_nws_grid.py`). American Samoa has no NWS grid: the page uses the NWS zone forecast (`api.weather.gov/zones/forecast/ASZ001/forecast`) |
| Snow on the ground | [NOAA NOHRSC snow analysis](https://www.nohrsc.noaa.gov/nsa/) (`mapservices.weather.noaa.gov`, lower 48 states). Alaska, Hawaii and the territories: [Open-Meteo](https://open-meteo.com/) models |
| Past snowfall (last 30 days) | [Open-Meteo](https://open-meteo.com/) weather models (estimate). The NWS has no such data |
| Live road status (Glacier) | [Glacier road status map](https://www.nps.gov/glac/planyourvisit/directions.htm) (`carto.nps.gov/user/glaclive`) |
| Park outlines (for the alert area) | [NPS park boundaries](https://www.nps.gov/subjects/gisandmapping/index.htm) (ArcGIS service of the NPS Land Resources Division) |
| Flash flood potential (southern Utah) | [NWS Salt Lake City Flash Flood Potential Rating](https://forecast.weather.gov/product.php?site=NWS&product=RRA&issuedby=SLC) (`api.weather.gov`) |
| Road events (closures and work zones with their road lines) | [NPS API road events](https://www.nps.gov/subjects/developer/api-documentation.htm) (`developer.nps.gov/api/v1/roadevents`) |
| Map tiles | [NPS Park Tiles](https://www.nps.gov/maps/tools/park-tiles/) (Standard and Slate), from the public NPS web maps on ArcGIS Online. Fallback: [OpenStreetMap](https://www.openstreetmap.org/copyright) standard tiles (`tile.openstreetmap.org`), © OpenStreetMap contributors |
| Weather warnings | [National Weather Service](https://www.weather.gov/documentation/services-web-api) (`api.weather.gov`) |
| Visits (ranking) | NPS Visitor Use Statistics, calendar year 2025 |
| Monthly visits | [NPS Visitor Use Statistics](https://irma.nps.gov/Stats/) (`irmaservices.nps.gov`) |
| Monthly climate | [Open-Meteo historical weather](https://open-meteo.com/en/docs/historical-weather-api) (`archive-api.open-meteo.com`) |
| Fall color, usual timing | [NASA MODIS land surface phenology (MCD12Q2)](https://lpdaac.usgs.gov/products/mcd12q2v061/), from the [ORNL DAAC MODIS web service](https://modis.ornl.gov/data/modis_webservice.html) |
| Nearby airports | [OurAirports](https://ourairports.com/data/) (public domain) |
| Fall color, this season | [USA National Phenology Network](https://www.usanpn.org/) (`services.usanpn.org`) |

If you do not give a key, the page uses the shared NPS `DEMO_KEY`. This key allows approximately 30 requests per hour from each IP address.

To use your own key:

1. Get a free key at [nps.gov/subjects/developer](https://www.nps.gov/subjects/developer/get-started.htm).
2. On the page, open **NPS API key**.
3. Paste the key and click **Save key**.

The page keeps your key only in your browser.

The page finds the type of each alert from keywords in the alert text. Read the alert text before you travel. The closure history and the road history are fixed data in the page. **Refresh data** does not change them.

## Monthly data

The monthly visits and weather data is in a separate file, `data/park-history.js`. The file keeps one value for each month from January 2023 to the last month with data. Old months do not change.

The script `scripts/fetch_history.py` adds only new months:

1. The script requests a month only after the month ends. For example, it requests October from November 1.
2. The script requests the new month for the first park only.
3. If the first park has no data for that month, the script stops. It does not request data for the other parks, and the file does not change.
4. If the first park has data, the script gets the month for all parks and adds it to the file.

The NPS statistics service has only final years. NPS makes a year final in the first quarter of the next year. For the months of the current year, the script reads the preliminary monthly visits from the IRMA report "Park YTD Version 1" (one park and one month for each request). The key `prelim` in the file is the first month with preliminary visits. On each run, the script asks the statistics service for these months again. When a month is final, the script writes the final value.

The page shows the visits for the last 3 calendar years in the file (for example 2024–2026). In a month without data for the newest year, the chart shows the year before the 3 years (for example 2023) in a gray color. The page tells you which visits are preliminary. The weather values are the averages of each calendar month over the last 36 months.

The workflow `.github/workflows/update-data.yml` runs the script and commits the file. The workflow runs:

- each Monday
- when the script or the workflow changes
- when you start it from the **Actions** tab

## Fall foliage data

The script `scripts/fetch_foliage.py` keeps two files:

- `data/foliage.js`: the usual timing of the fall color. For each park and year, it keeps the day when the greenness starts to drop, the middle of the leaf change and the day when the leaves are off. NASA publishes one year at a time, 1 to 2 years late. The script adds only new years, and it checks the first park first.
- `data/foliage-now.js`: the reports of colored and falling leaves within 50 km of each park in the last 14 days. The script gets these reports only from Aug 15 to Dec 15.

The workflow `.github/workflows/update-foliage.yml` runs the script each Monday.

## Park outline data

The file `data/park-bounds.js` keeps a simple outline of each park and the NWS zones inside the park. The page uses it to find the weather alerts for the whole park. The script `scripts/build_bounds.py` makes it. The workflow `.github/workflows/build-bounds.yml` runs the script when the script changes, or when you start it from the **Actions** tab. Park boundaries and NWS zones change very little, so no schedule runs it.

## Seasonal closure data

The script `scripts/fetch_seasonal.py` makes `data/seasonal.js`. It gets the seasonal closures of campgrounds and visitor centers from the NPS API, and the open dates of each year from the datasets on the Yosemite seasonal dates page. The workflow `.github/workflows/update-seasonal.yml` runs it each Monday. To use your own NPS key, add it as the repository secret `NPS_API_KEY`.

## Airport data

The file `data/airports.js` keeps the nearby airports of each park. The script `scripts/build_airports.py` makes it from the OurAirports data. Airports change very little, so no schedule refreshes this file. The workflow `.github/workflows/build-airports.yml` makes it again when the script changes, or when you start it from the **Actions** tab. You can also run:

```sh
python3 scripts/build_airports.py
```

## Run the page on your computer

All the page code is in `index.html`. There is no build step. Start a local server, because the page loads `data/park-history.js` when you open a park:

```sh
python3 -m http.server 8000
```

Then go to http://localhost:8000.

## Publish

GitHub Pages serves the site from the `gh-pages` branch. To publish a change, push it to `gh-pages`.

## Specification

The file [`spec.md`](spec.md) records all the requirements for this repository.
