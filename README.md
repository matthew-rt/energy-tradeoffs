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
    - Any pixel within 2km of an airport

- Roads:
    - Any pixel within 200m of a road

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

We're assuming a density of 50MW/km^2 for solar

### Geotechnical/Safety constraints:

- Solar load factor:
    - Any pixel with a solar load factor of less than 10% is excluded 

- Airports:
    - Any pixel with 20m of an airport

- Roads:
    - Any pixel with 20m of a road

- Waterways:
    - Waterways excluded

- Forest
    - Forest excluded, no buffer

- Public green spaces
    - Public green spaces excluded

### Hard Constraints (users can toggle on or off):

- Biodiversity:
    - All Ramsar sites, no buffer around
    - All SPAs, no buffer 
    - All Special sites of Scientific interest
    - All Special Areas of conservation

- World Heritage sites
    - All World Heritage sites excluded

### Soft Constraints (users can select 1 of several levels, where the highest level is the most extreme protection):

- Farm land use types
    - Level 1: No Restrictions
    - Level 2: No building on grade 2 Farmland
    - Level 3: No building on grade 1 or 2 farmland

- Landscape protection:
    - Level 1: No protections
    - Level 2: National Parks protected
    - Level 3: National Parks and Areas of outstanding natural beauty protected
    - Level 4: Green Belt protected

- Listed Buildings:
    - Level 1: 100m set back for listed buildings
    - Level 2: 500m set back for listed buildings
    - Level 3: 1000m set back for listed buildings

- Building set back:
    - Level 1: No buffer
    - Level 2: 200m buffer

Finally, a constraint is applied which removes any parcel of land which is less than 10,000m^2

