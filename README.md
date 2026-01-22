# energy-tradeoffs

This project aims to create a webpage where users can explore the tradeoffs at play in onshore wind  deployment.

First, we need to work out the maximum possible land where onshore wind could be deployed, based on the geotechnical/safety constraints below. This will result in the headline total capacity number for each region.



Geotechnical/Safety constraints:
    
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

We'll then implement hard constraints (where users can either have controls on or off)
    
Hard Constraints:

    - Biodiversity:
        - All Ramsar sites, plus 2km buffer around 
        - All SPAs, plus 2km buffer 1
        - All Special sites of Scientific interest
        - All Special Areas of conservation

    - World Heritage sites
        - All World Heritage sites excluded

We'll then implement soft contraints, where users can select 1 of several levels (where the highest level is the most extreme protection)

Soft Constraints:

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

Finally, a constraint will be applied which removes any parcel of land which is less than 50,000m^2
I'll need to compute every combination of these options, which should mean I have 120 different combinations to investigate.