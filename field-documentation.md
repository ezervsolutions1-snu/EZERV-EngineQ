# EngineQ – Agricultural Field Study & Problem Identification

**EZERV SOLUTIONS**

## 1. Field Visit Overview

As part of the EngineQ project under EZERV Solutions, a field visit was conducted to **Kurinjipadi, Cuddalore District, Tamil Nadu**, to interact with local landowners and understand the practical challenges faced in agricultural activities.

The primary objective of the visit was to understand existing farming practices, irrigation methods, soil conditions, equipment usage and the difficulties encountered by farmers. The interactions were intended to help identify real-world agricultural problems that could potentially be addressed through technology, automation, data analytics and predictive modelling.

## 2. Agricultural Practices & Field Observations

### 2.1 Crops Cultivated

The major crops cultivated in the region include:

- Urad Dal (Black Gram)
- Gingelly (Sesame)
- Casuarina (Savukku)
- Groundnut

Farmers also cultivate smaller urad dal plants alongside their primary crops. These are harvested along with the weeds (This practise is followed to reduce soil area that could potentially be used by weeds, increasing crop yield and directing nutrients to crops needing it, and reduce labour or the usage of weedicides.), reducing the need for additional labour and associated expenses.

### 2.2 Soil Types & Land Characteristics

- Different soil varieties, including clayey and alluvial soils, are found in the region.
- Agricultural land is broadly classified into:
  - **Nanjai:** Land that supports cultivation under wet or waterlogged conditions.
  - **Punjai:** Land used for crops such as Casuarina and groundnut, generally under drier conditions.
- The agricultural land is uneven, resulting in irregular water distribution across different locations.
- Since the fields have varying elevations and soil characteristics, water does not reach all portions of the land uniformly.

### 2.3 Irrigation System

- Farmers primarily use a cylindrical submersible motor and pump setup installed at approximately 200 feet.
- Pipes are connected and distributed across different locations in the agricultural land.
- The existing irrigation process follows a largely fixed schedule.
- Motors are switched on at approximately 9 PM and are generally switched off the following morning.
- Irrigation schedules are modified depending on rainfall patterns and the farmers' observations and experience.
- There is currently limited use of sensor-based monitoring or data-driven irrigation scheduling.

### 2.4 Seeds & Germination

Farmers generally prefer privately certified seeds over government-provided seeds.

Based on the farmers' observations:

- Private certified seeds have an approximate germination rate of 80%.
- Government-provided seeds have an approximate germination rate of 40%.

Consequently, private certified seeds are preferred more frequently due to their perceived reliability and better germination performance.

### 2.5 Labour Shortage & Human Errors

- Labour availability is a major concern in the region.
- Even when workers are available, they often demand higher wages.
- Farmers generally rely on their own experience and knowledge when deciding the appropriate fertilisers and medicines for crops.
- However, workers sometimes apply incorrect medicines or chemicals despite receiving instructions from the landowners.
- This introduces human errors into the agricultural process and can affect crop health and yield.

### 2.6 Fertiliser & Pesticide Usage

- Farmers primarily determine the condition of their crops based on their visible growth and eventual yield.
- Decisions regarding fertilisers, pesticides and other medicines are largely based on past experience and observations.
- There is a requirement for more reliable, data-backed methods to identify soil deficiencies and determine appropriate agricultural inputs.
- Farmers also expressed concerns regarding the expenses associated with chemical fertilisers and pesticides.

### 2.7 Water Quality & Environmental Conditions

- Farmers reported that groundwater has become increasingly saline, which they associate with nearby Neyveli coal mining activities.
- Since borewell water is a primary irrigation source, increased salinity is a concern for agricultural productivity.
- Despite the region generally receiving sufficient rainfall (geographically yes, but the current trends showcase lower rainfall trends), farmers reported relatively low rainfall during the current year.
- Both drought and flood conditions remain important external risks affecting agricultural activities.

### 2.8 Existing Technology & Equipment

- Farmers are aware of applications such as Plantix, which help identify plant diseases through photographs.
- However, they expressed interest in a similar solution for identifying soil nutrient deficiencies. (and weed identification at earlier plant stages - seedlings stage - especially for - Horsetail Weed/Barnyard Grass and paddy )
- They also highlighted the lack of accessible and reliable soil-testing services.
- The equipment observed during the visit included **ROTASYON AY-FA 700 (China-made)**.

### 2.9 Equipment Maintenance & Repair

- Agricultural equipment experiences considerable wear and tear, with some equipment requiring replacement or repair within approximately 6–12 months.
- Improper handling and maintenance can further reduce equipment lifespan.
- Repair parts and skilled repair personnel are not always readily available.
- Equipment failures can significantly delay agricultural activities.
- One instance mentioned by the farmers involved a delay of approximately six weeks in sowing due to equipment failure.

### 2.10 Other Observations

- Farmers reported that crop insurance is currently not part of their agricultural arrangements.
- Farming decisions are heavily dependent on individual experience and knowledge passed down over several years.
- There is considerable scope for introducing accessible, affordable and reliable technological solutions without making existing farming practices unnecessarily complicated.



---



## 3. Identified Problems & Feasibility Analysis

The following problems were identified during the field visit. They have been arranged from relatively feasible to more complex or impractical solutions, considering the technical requirements, implementation cost, scalability and available resources.

### 3.1 Automation of the Pumping System

**Problem Identified:**

The current irrigation system operates primarily on a fixed schedule. Farmers switch on the motor at approximately 9 PM and return the following morning to switch it off.

The duration and frequency of irrigation are adjusted based on rainfall patterns and personal experience rather than actual measurements of soil moisture or water requirements.

Additionally, the uneven terrain and varying soil characteristics result in non-uniform water distribution across the agricultural land.

**Proposed Solution:**

Develop an intelligent irrigation management system that can automate the pumping process based on real-time field conditions.

Potential features include:

- Soil moisture monitoring at different locations.
- Automated motor switching based on moisture thresholds.
- Monitoring irrigation duration and water usage.
- Incorporating rainfall information into irrigation decisions.
- Providing alerts and remote monitoring capabilities.
- Considering different soil types and crop requirements when determining irrigation schedules.

**Feasibility: HIGH**

This is one of the most practical problems to address through IoT and automation. The existing pump infrastructure can potentially be integrated with sensors and controllers without replacing the entire irrigation setup.

It also provides opportunities for data collection, predictive modelling and optimisation of water consumption.

### 3.2 Equipment Failure Prediction & Preventive Maintenance

**Problem Identified:**

Agricultural equipment experiences frequent wear and tear, sometimes requiring repairs or replacement within 6–12 months.

Improper handling, maintenance issues and the unavailability of spare parts and skilled technicians further aggravate the problem.

Equipment failure can directly affect agricultural timelines, with farmers reporting instances where sowing was delayed by approximately six weeks.

**Proposed Solution:**

Develop a predictive maintenance system that monitors equipment conditions and identifies potential failures before they occur.

Potential features include:

- Monitoring equipment parameters such as vibration, temperature and operating duration.
- Identifying unusual operating patterns.
- Predicting possible equipment degradation.
- Providing maintenance alerts based on usage and observed conditions.
- Maintaining equipment usage and maintenance history.

**Feasibility: HIGH–MODERATE**

This problem is technically achievable using IoT sensors and machine learning models. However, reliable failure prediction requires sufficient operational data covering normal and abnormal equipment behaviour.

A prototype can initially focus on monitoring equipment health and identifying anomalies before progressing towards more accurate failure prediction.

### 3.3 Soil Nutrient Identification

**Problem Identified:**

Farmers largely depend on experience and visible crop conditions to determine the type of fertilisers and medicines required.

Although applications such as Plantix support plant disease identification through photographs, farmers expressed a need for a comparable solution that could help identify soil nutrient deficiencies.

They also reported difficulties accessing reliable soil-testing services and obtaining timely, useful results.

**Proposed Solution:**

Develop a soil analysis and recommendation system that helps identify nutrient deficiencies and provides appropriate agricultural recommendations.

Potential features include:

- Collecting soil parameters such as pH, electrical conductivity (EC), moisture and other measurable characteristics.
- Analysing available soil test results.
- Identifying potential nutrient deficiencies.
- Providing crop-specific fertiliser recommendations.
- Maintaining historical soil data for individual agricultural plots.

**Feasibility: MODERATE**

This is a valuable problem, but accurate nutrient identification is more complicated than simply measuring soil moisture or pH.

Different nutrients require different testing methods, and low-cost sensors cannot reliably identify every macro- and micronutrient directly.

A practical approach would be to combine sensor measurements with laboratory soil-test data and develop a recommendation model using verified datasets.

### 3.4 Plant Disease Identification

**Problem Identified:**

Farmers depend heavily on experience to identify crop diseases and decide which medicines or pesticides should be applied.

Incorrect identification or application of medicines can result in unnecessary expenditure and potentially affect crop health.

**Proposed Solution:**

Integrate an image-based plant disease identification feature into the EngineQ application.

Potential features include:

- Uploading photographs of affected plants.
- Identifying possible diseases using image classification.
- Providing preliminary information about the identified condition.
- Suggesting appropriate next steps for verification.
- Cross-checking recommendations with reliable agricultural information.

**Feasibility: MODERATE–HIGH**

Existing applications such as Plantix already provide similar functionality. Therefore, developing an entirely new disease identification model may not be necessary.

Instead, EngineQ could explore integrating an existing solution or using an available model as an additional verification feature. Recommendations involving pesticides should be validated against reliable agricultural guidance rather than relying solely on image predictions.

### 3.5 Transition Towards Organic Farming

**Problem Identified:**

Farmers expressed concerns about the increasing expenses associated with chemical fertilisers and pesticides.

However, they continue using them because they depend on the resulting crop yield for their livelihood.

A shift towards organic farming would be desirable only if it could maintain economically viable yields.

**Proposed Solution:**

Explore a gradual transition towards more sustainable agricultural practices through data-backed recommendations.

Potential features include:

- Monitoring soil health over multiple cultivation cycles.
- Identifying opportunities to reduce unnecessary chemical applications.
- Exploring organic alternatives based on crop requirements.
- Comparing the costs and outcomes of different farming practices.
- Tracking changes in soil parameters and crop yield over time.

**Feasibility: MODERATE–LOW**

This is a long-term problem rather than one that can be solved through a single application or device.

A successful transition requires field trials, crop-specific knowledge, farmer acceptance and reliable evidence that alternative practices can maintain economically viable yields.

### 3.6 Weed Identification

**Problem Identified:**

Farmers with several decades of experience can distinguish between weeds and crops through visual observation and familiarity with the field.

However, automating this process is considerably more difficult.

Agricultural fields contain multiple crop varieties, weeds, trees and other vegetation. Similarities in colour, shape and growth patterns make accurate identification challenging.

**Proposed Solution:**

Explore computer vision-based weed identification using cameras and image-processing techniques.

Potential features include:

- Capturing field images through strategically positioned cameras.
- Identifying crop and weed characteristics.
- Analysing parameters such as colour, shape and growth patterns.
- Classifying vegetation using trained machine learning models.

**Feasibility: LOW**

Although computer vision can be used for weed identification, implementing it across large agricultural fields is challenging.

Differences in lighting, crop growth stages, vegetation density and environmental conditions can significantly affect accuracy.

Furthermore, installing and maintaining cameras across extensive agricultural areas would increase the implementation cost.

A controlled, small-scale prototype may be possible, but large-scale deployment is considerably less practical.

### 3.7 Water Salinity Reduction / Filtering

**Problem Identified:**

Farmers reported that groundwater has become increasingly saline, which they associate with nearby Neyveli coal mining activities.

Since borewell water is used for irrigation, increased salinity can negatively affect soil conditions and crop productivity.

**Proposed Solution:**

Explore technologies that can reduce the salinity of irrigation water.

Potential approaches include:

- Assessing water quality through electrical conductivity measurements.
- Investigating suitable desalination technologies.
- Exploring reverse osmosis and other treatment methods.
- Evaluating the feasibility of treating irrigation water at an agricultural scale.

**Feasibility: LOW**

Water desalination is technically possible, but treating large volumes of water required for agricultural irrigation can be expensive.

The process may involve significant energy consumption, infrastructure requirements and challenges associated with disposing of concentrated saline waste.

Additionally, the actual water composition and salinity levels must be established before selecting an appropriate treatment method.

Therefore, this is a technically complex and potentially expensive problem to address at an individual farm level.

### 3.8 Drought & Flood Management

**Problem Identified:**

Rainfall patterns are unpredictable, with farmers reporting insufficient rainfall during the current year despite the region generally receiving adequate rainfall.

Droughts and floods are external environmental conditions that can significantly affect crop growth and yield.

**Possible Technological Intervention:**

Although these conditions cannot be directly controlled, their impact can potentially be reduced through:

- Weather monitoring and rainfall forecasting.
- Early warning notifications.
- Irrigation planning based on weather information.
- Monitoring soil moisture and water availability.
- Identifying potential flood-risk conditions.

**Feasibility: LOW AS A DIRECT SOLUTION**

Droughts and floods are large-scale environmental challenges that cannot be eliminated through a farm-level technological solution.

However, their effects can be mitigated through better monitoring, forecasting and agricultural planning.



---



## 4. Comparative Feasibility Assessment

| **Problem**                  | **Feasibility**      | **Key Consideration**                                        |
| ---------------------------- | -------------------- | ------------------------------------------------------------ |
| Pumping system automation    | High                 | Existing infrastructure can be automated using IoT.          |
| Equipment failure prediction | High–Moderate        | Requires equipment monitoring and operational data.          |
| Soil nutrient identification | Moderate             | Requires reliable testing and verified datasets.             |
| Plant disease identification | Moderate–High        | Existing solutions can potentially be integrated.            |
| Organic farming transition   | Moderate–Low         | Requires long-term field validation and yield comparison.    |
| Weed identification          | Low                  | Complex computer vision requirements and scalability issues. |
| Water salinity reduction     | Low                  | High infrastructure and operational costs.                   |
| Drought and flood management | Low (direct control) | Focus should be on prediction and mitigation.                |

## 5. Key Takeaways from the Field Visit

The interaction with farmers in Kurinjipadi highlighted several important observations:

1. **Dependence on Experience:** Most agricultural decisions, including irrigation scheduling, fertiliser selection and pesticide application, are based on years of personal experience rather than measurable data.
2. **Need for Affordable Automation:** Existing agricultural infrastructure offers opportunities for automation, particularly in irrigation management.
3. **Limited Access to Reliable Information:** Farmers expressed the need for accessible soil-testing solutions and dependable recommendations.
4. **Labour and Equipment Constraints:** Labour shortages, high wages, frequent equipment failures and the unavailability of repair services affect agricultural productivity.
5. **Environmental Challenges:** Groundwater quality, irregular rainfall and changing environmental conditions introduce additional uncertainty into farming.
6. **Technology Must Be Practical:** Any proposed solution must be affordable, easy to operate and suitable for actual field conditions. It should complement farmers' existing knowledge rather than require them to completely change their practices.

## 6. Conclusion & Direction for EngineQ

The field visit provided valuable insight into the practical challenges faced by farmers and highlighted the gap between traditional experience-based agricultural practices and data-driven decision-making.

Among the identified problems, **intelligent irrigation management, equipment health monitoring and soil nutrient analysis** offer promising opportunities for technological intervention.

These problems also align with the potential application of IoT, sensor-based monitoring, machine learning and optimisation techniques.

Rather than attempting to address every agricultural challenge simultaneously, EngineQ can focus on identifying a practical problem, collecting relevant field data, developing a measurable solution and validating its effectiveness under real-world agricultural conditions.

The ultimate objective is to develop a solution that is not only technically feasible but also affordable, reliable and genuinely useful to farmers.



## Future scope : \
//Which solution would be extendable to all agricultural lands, with simpler set up costs that can be deployed to any land type?
