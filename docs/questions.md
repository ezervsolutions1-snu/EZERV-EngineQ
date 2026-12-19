# ENGINEQ – Farmer Questionnaire

**Purpose:** To understand existing farming practices, irrigation methods, operational challenges, and technical requirements for developing and evaluating the EngineQ smart irrigation optimization system.

---

## Section 1: General Farming Information

### Q1. What crops do you currently grow, and approximately how much land do you cultivate?

- **Main crops:**
- **Cultivated area:**

### Q2. What are the biggest challenges you face in your farming activities?

### Q3. Where do you get water for farming, and how reliable is that source throughout the year?

- Has water availability changed over the years?
- Are there any water-sharing arrangements or disputes with other farmers?

---

## Section 2: Irrigation and Water Management

### Q4. How do you decide when and how much to irrigate your crops?

- Do you follow a fixed schedule or decide based on what you observe in the field?
- How do you check whether the soil needs water?
- How often do you irrigate, and how long does each irrigation session last?

### Q5. How does electricity supply fit in with your irrigation activities?

- At what hours is electricity usually available?
- What do you do if the power supply stops in the middle of irrigation?

### Q6. What problems, if any, do you face with your pump or irrigation equipment?

- How often does the pump or equipment break down?
- Who usually repairs it?
- How long does it typically take to get it working again?
- How much does it cost?
- Are there any insurance schemes available for crop or equipment failure? Are they implemented effectively?

### Q7. What difficulties do you face after harvesting, such as storage, transportation, finding buyers, market prices or crop losses?

---

## Section 3: Farming Operations and Challenges

### Q8. What technology or machinery do you currently use in farming?

- How has your experience been using it?
- What works well, and what does not?

### Q9. What are the main activities you and your workers perform during a typical farming day?

### Q10. Have you faced problems related to crop damage, weather, soil testing, seeds, fertilizers, pesticides or the quality of agricultural inputs?

### Q11. Is labour availability a challenge during any particular stage of farming?

### Q12. What are your major farming expenses? Which expenses have increased the most?

### Q13. Do you use loans, crop insurance, government schemes or subsidies? Have you faced difficulties accessing them?

### Q14. When your pump or other equipment needs repair, how do you get it fixed? Are mechanics or spare parts easily available?

### Q15. Are there any other challenges, such as wildlife, theft or difficulties involving family responsibilities, that affect your farming?

---

## Section 4: Technical Requirements for Smart Irrigation

### Q16. Sampling Interval

After irrigation or rainfall, how quickly does your soil dry out enough to require attention: within hours or days?

### Q17. Transmission Interval

If you received an irrigation alert 15 minutes late, would that cause any problems? What about a delay of 2 hours?

### Q18. Model Explainability

Would you trust an irrigation recommendation if the system did not explain why it made that recommendation? What information would help you trust it?

### Q19. Variation in Soil Moisture

Does one part or corner of your farm dry faster than the rest?

### Q20. Overwatering vs. Underwatering

What would be more harmful to your crops: overwatering or underwatering? Why?

---

## Section 5: Additional Questions for Irrigation Optimization

### Q21. Water Consumption

Approximately how much water do you use during one irrigation session?

- Do you measure the water usage?
- If not, can you estimate it based on pump operating time?

### Q22. Soil Moisture Assessment

How do you determine that the soil has become too dry and irrigation is necessary?

- Do you check by touching the soil, observing the crops or relying on experience?
- Do you use any soil moisture measuring devices?

### Q23. Weather-Based Irrigation Decisions

Do you change your irrigation schedule based on weather forecasts or expected rainfall?

- Have you ever irrigated just before unexpected rainfall?
- How do you decide whether to postpone irrigation?

### Q24. Water Pressure and Flow

Does water pressure or flow reduce when water is supplied to multiple plots simultaneously?

### Q25. Soil Type and Water Retention

What type of soil is present in your farmland, and does its water-retention capacity vary across different plots?

### Q26. Pump Capacity

What is the approximate capacity of your irrigation pump (HP), and how much water does it deliver per minute, if known?

### Q27. Willingness to Adopt Smart Irrigation Technology

Would you be willing to use soil moisture sensors or a mobile application to manage irrigation?

- What would be your main concerns regarding cost, maintenance, reliability or ease of use?

---

## Additional Technical Data to Record During Farm Visits

The following information should be collected separately during each farm visit to support the development and evaluation of the EngineQ optimization model.

| Parameter | Information to Collect | Unit / Format |
|---|---|---|
| Land area | Total cultivated area | Acres |
| Soil type | Sandy / Clayey / Loamy | Category |
| Crop growth stage | Current growth stage | Description |
| Number of plots/zones | Total number of plots | Count |
| Pump capacity | Rated pump capacity | HP |
| Water delivery rate | Water delivered by pump | Litres/minute |
| Electricity schedule | Available electricity hours | Hours |
| Irrigation duration | Duration of each session | Minutes / Hours |
| Irrigation frequency | Number of irrigation sessions | Per day / week |
| Water source distance | Distance from source to farmland | Metres |
| Water consumption | Water used per irrigation session | Litres/session |

---


## Purpose of Data Collection for EngineQ

The collected information will help identify real-world farming constraints and establish realistic parameters for the EngineQ smart irrigation optimization workflow.

The data will support:

1. **Experimental Design:** Identifying important irrigation factors and their operating ranges.
2. **Predictive Modelling:** Understanding relationships between irrigation decisions, water consumption, soil conditions and crop requirements.
3. **Optimization:** Evaluating configurations that balance water usage, irrigation timing, energy consumption and crop requirements.
4. **Validation:** Comparing simulated optimization results against actual farming practices and observations.

**Note:** Farmer responses and field measurements will be treated as separate data sources. Unknown or estimated values should not be presented as experimentally measured results.