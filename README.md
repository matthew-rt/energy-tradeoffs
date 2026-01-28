# energy-tradeoffs

This project aims to create webpages where users can explore the tradeoffs at play in renewable energy deployment.

## Wind

The wind tradeoffs tool (`wind-tradeoffs.html`) shows the maximum possible land where onshore wind could be deployed, based on the geotechnical/safety constraints below. This results in the headline total capacity number for each region.

### Geotechnical/Safety constraints:

- Wind speed:
    - Any pixel with wind speed less than 6m/s at 100 m/s excluded.

- Slope:
    - Any pixel with a slope greater than 15 degrees

- Airports:
    - Any pixel with 2km of an airport

- Roads:
    - Any pixel with 200m of a road

- Waterways:
    - Waterways excluded

- Forest
    - Forest excluded plus 50m buffer

- Public green spaces
    - Public green spaces excluded

### Hard Constraints (users can toggle on or off):

- Biodiversity:
    - All Ramsar sites, plus 2km buffer around
    - All SPAs, plus 2km buffer 1
    - All Special sites of Scientific interest
    - All Special Areas of conservation

- World Heritage sites
    - All World Heritage sites excluded

### Soft Constraints (users can select 1 of several levels, where the highest level is the most extreme protection):

- Landscape protection:
    - Level 1: No protections
    - Level 2: National Parks protected
    - Level 3: National Parks and Areas of outstanding natural beauty protected
    - Level 4: Green Belt protected

- Listed Buildings:
    - Level 1: 500m set back for listed buildings
    - Level 2: 1000m set back for listed buildings
    - Level 3: 1500m set back for listed buildings

- Building set back:
    - slider for building set back, with levels:
    250, 500, 750, 1000, 1250

Finally, a constraint is applied which removes any parcel of land which is less than 50,000m^2

This means 240 different combinations are pre-computed.

## Solar

(Coming soon)
