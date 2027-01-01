# EngineQ --- Unified Agri Alert System

## Architecture Design Requirements and 2 January Review Deliverables

**Project:** EZERV EngineQ\
**Review date:** 2 January 2027\
**Status:** Proposed architecture; team approval required.

## 1. Purpose

This document defines the architecture work required for the 2 January
design review. The proposed Unified Agri Alert System brings together
information from farm sensors, weather sources, farmer inputs and image
analysis; interprets that information; and delivers understandable
alerts and recommendations to farmers through a mobile application.

The review is to agree on system boundaries, components, data flows,
interfaces, technology choices, assumptions and implementation
priorities. It is **not** a requirement to implement every sensor, AI
model or mobile feature by this date.

## 2. Field-study basis and scope

The EngineQ field documentation records observations from Kurinjipadi,
Cuddalore District, Tamil Nadu:

-   Fixed-schedule irrigation and limited sensor-based monitoring.
-   Uneven land and varying soil characteristics causing non-uniform
    water distribution.
-   Concerns about rainfall variability, drought and flood conditions.
-   Interest in more reliable soil information and nutrient-deficiency
    guidance.
-   Crop-disease identification as a potential use case.
-   Interest in early-stage weed identification, assessed as technically
    difficult.
-   Equipment wear, maintenance challenges, spare-part availability and
    delays caused by equipment failure.
-   A need for affordable, practical tools that complement farmers'
    knowledge.

The field document assesses irrigation automation as high feasibility;
equipment monitoring as high--moderate; soil nutrient identification as
moderate; plant disease identification as moderate--high; and weed
identification as low feasibility.

**Scope clarification:** Fuel-level monitoring is part of the current
Unified Agri Alert concept, but the field-study document does not record
a specific fuel-level requirement or observation. Treat it as a proposed
extension until the team validates the need, target equipment and
sensing method with farmers.

## 3. System objectives

The system shall: 1. Maintain a digital profile of each farmer, farm,
plot, crop and relevant device/equipment. 2. Receive agricultural
observations from supported sources. 3. Validate and standardize
incoming data before use. 4. Evaluate observations using transparent
rules and, where justified, validated ML models. 5. Generate a
consistent alert record regardless of the producing module. 6.
Prioritize alerts and avoid repeatedly sending the same unchanged
warning. 7. Provide the observation, reason, timestamp, source and
suggested next step. 8. Retain historical readings and alerts for trend
review. 9. Allow new agricultural modules to be added without
redesigning the platform. 10. Distinguish measured, externally sourced,
calculated, simulated and model-predicted values.

## 4. Proposed system scope

### 4.1 Modules to represent

  ---------------------------------------------------------------------------
  Module            Inputs            Intended output       Initial
                                                            implementation
                                                            position
  ----------------- ----------------- --------------------- -----------------
  Weather           Forecast/API      Rain, heat, wind and  Include in first
                    data,             other weather-risk    demonstrator
                    weather-station   alerts                using an
                    observations                            available source

  Soil condition    Moisture,         Soil-condition alerts Start with
                    temperature, pH   and trends            moisture; pH/EC
                    and EC where                            only with
                    available                               suitable sensors
                                                            or test results

  Crop health       Farmer-uploaded   Possible              Design now;
                    crop photographs  disease/stress        integrate after
                    and crop context  classification and    dataset and
                                      verification prompt   license review

  Weed              Field/plant       Possible weed/crop    Experimental
  identification    images and crop   classification        module; do not
                    context                                 promise
                                                            field-ready
                                                            performance

  Equipment/fuel    Equipment         Low-fuel or           Equipment
                    identity, fuel    equipment-condition   monitoring is
                    readings if       alert                 grounded in field
                    supported,                              observations;
                    operating hours                         fuel sensing
                    and/or condition                        requires
                    readings                                validation

  Advisory          Alert, crop,      Contextual next-step  Start with
                    growth stage,     guidance              reviewed rules;
                    location and                            expert validation
                    trusted                                 for high-impact
                    references                              advice

  Mobile            Approved alert    Push notification and Include in
  notifications     records           alert history         architecture;
                                                            implement a
                                                            minimal path
                                                            first
  ---------------------------------------------------------------------------

### 4.2 Explicitly out of scope for the first demonstrator

Unless separately approved, the first demonstrator will not: -
Automatically switch the farm pump or other machinery. - Diagnose every
crop disease or weed species. - Claim to measure all soil nutrients
using low-cost moisture/pH sensors. - Issue pesticide or fertilizer
prescriptions solely from an image-model prediction. - Guarantee yield
improvement, water savings or equipment-failure prediction without field
validation. - Implement large-scale production deployment or a fleet of
distributed edge devices. - Claim AI replaces a qualified agricultural
expert or the farmer's judgement.

## 5. High-level architecture requirements

The architecture shall show five logical layers.

### Layer 1 --- Data sources

-   Weather API / weather station / trusted weather advisory source.
-   Soil sensors and/or laboratory soil-test results.
-   Equipment telemetry and optional fuel-level sensor.
-   Farmer-uploaded crop and weed photographs.
-   Farmer-entered observations and farm/crop details.

### Layer 2 --- Data acquisition

-   REST/HTTP connector for external APIs.
-   MQTT consumer or IoT gateway for sensor telemetry.
-   Image-upload API for photographs.
-   Authenticated forms/API for farmer-entered information.

The design shall state how source identity, farm/plot identity, device
identity, timestamp and units are attached to incoming records.

### Layer 3 --- Unified data platform

-   Input validation and data-quality checks.
-   Unit and format normalization.
-   Farm, plot, crop, growth-stage and device registry.
-   Database/storage.
-   Historical readings and alert history.

### Layer 4 --- Agricultural intelligence

-   Weather risk analysis.
-   Soil-condition analysis.
-   Crop-health image analysis.
-   Weed image analysis.
-   Equipment/fuel monitoring.
-   Rule-based alert evaluation.
-   Advisory generation.

Each module shall return a result to the common alert pipeline. Modules
shall not independently send push notifications.

### Layer 5 --- Alert delivery

-   Standard alert event creation.
-   Severity/priority assignment.
-   Duplicate suppression and alert-state updates.
-   Advisory attachment.
-   Optional expert review for uncertain/high-impact cases.
-   Notification service.
-   Farmer mobile app and internal/admin view.

## 6. Low-level component requirements

  --------------------------------------------------------------------------
  Component                  Responsibility          Minimum output
  -------------------------- ----------------------- -----------------------
  `weather_connector`        Fetch/map weather data  Normalized weather
                                                     observation/forecast

  `mqtt_consumer`            Receive device messages Raw telemetry with
                                                     topic and receive
                                                     metadata

  `image_upload`             Receive/store image     Image reference and
                             safely                  capture metadata

  `data_validator`           Check fields, types,    Validated record or
                             ranges and timestamps   rejection reason

  `normalizer`               Convert units and       Canonical observation
                             source formats          

  `farm_registry`            Resolve farmer, farm,   Valid entity references
                             plot, crop and device   

  `weather_analyzer`         Evaluate configured     Weather risk result
                             weather risks           

  `soil_analyzer`            Evaluate readings       Soil-condition result
                             against contextual      
                             rules                   

  `crop_health_service`      Run approved model      Candidate class,
                                                     confidence and model
                                                     version

  `weed_detection_service`   Run suitable weed model Candidate
                                                     class/detection,
                                                     confidence and version

  `equipment_monitor`        Evaluate                Equipment event
                             fuel/usage/condition    
                             data                    

  `alert_engine`             Convert module results  Standard alert event
                             into common alert       

  `severity_service`         Apply documented        Severity and reason
                             priority rules          

  `deduplication_service`    Avoid repeated          New/update/suppress
                             identical alerts        decision

  `advisory_service`         Retrieve reviewed       Advisory text/reference
                             guidance                and applicability

  `notification_service`     Deliver approved alert  Delivery status/message
                                                     ID

  `audit_logger`             Record processing and   Traceable event log
                             user actions            
  --------------------------------------------------------------------------

The team may change component names, but each responsibility must be
assigned clearly.

## 7. Common data and alert contracts

### 7.1 Canonical observation

Define a common observation structure containing, where applicable:
observation ID; farm and plot IDs; device/source ID; category and
parameter; value and unit; observation and ingestion timestamps;
location/plot reference; quality flag; source type (sensor, API, farmer
entry, lab result or model output); and optional metadata.

Not every source supplies every field. Missing or unknown values must be
represented explicitly.

### 7.2 Standard alert event

All modules shall map their output to a shared alert schema
containing: - alert ID and farmer/farm/plot reference - category and
alert type - severity - human-readable title and message - observed
value and unit, when applicable - configured threshold/rule, when
applicable - source and observation time - generated time - confidence
and model/version information, when applicable - advisory/reference -
status (new, acknowledged, resolved, dismissed, etc.)

A model confidence score is not the same as agricultural risk severity.
Keep them separate.

### 7.3 Illustrative example

``` json
{
  "alert_id": "ALT_001",
  "farm_id": "FARM_001",
  "plot_id": "PLOT_01",
  "category": "SOIL",
  "type": "LOW_SOIL_MOISTURE",
  "severity": "HIGH",
  "message": "Soil moisture is below the configured threshold.",
  "observed_value": 18,
  "unit": "%",
  "threshold": 25,
  "source": "SOIL_SENSOR_01",
  "observed_at": "2027-01-02T04:30:00Z",
  "confidence": null,
  "status": "NEW"
}
```

The threshold and severity are examples only, not validated agronomic
recommendations.

## 8. Data-flow diagrams required

The design package shall contain: 1. System context diagram: farmer,
mobile app, backend, data providers, sensors and agricultural expert. 2.
High-level architecture diagram: five logical layers and connections. 3.
Sensor-to-alert flow: device → MQTT/gateway → validation →
storage/analysis → alert engine → notification → app. 4. Image-to-alert
flow: farmer upload → image storage → model inference →
confidence/quality handling → alert/advisory → app. 5. Alert lifecycle:
new → delivered → acknowledged → resolved/dismissed, including duplicate
and failed-delivery paths. 6. Deployment view: mobile device, backend
host, database, broker and external providers.

Every diagram must have a title, labelled arrows and a short
explanation. Show external services as dependencies, not EngineQ-owned
components.

## 9. Database design requirements

The logical data model shall include at least: - Farmer/User - Farm -
Plot/Field - Crop and crop-cycle/growth-stage information -
Device/Equipment - Observation/SensorReading - UploadedImage or
ImageReference - ModelInference - Alert - Advisory/KnowledgeReference -
NotificationDelivery - MaintenanceRecord, if equipment monitoring is
included

Show primary keys, foreign-key relationships and relationships between
plot, crop cycle, readings and alerts. Avoid storing large image
binaries directly in ordinary relational tables without a specific
reason; store an image reference and metadata.

## 10. Technology selection requirements

The following is a proposed initial stack, subject to team approval:

  -----------------------------------------------------------------------
  Area                    Proposed option         Reason
  ----------------------- ----------------------- -----------------------
  Backend                 Python + FastAPI        API development and
                                                  Python ML ecosystem

  Mobile                  Flutter                 Cross-platform farmer
                                                  application

  Sensor messaging        MQTT                    Lightweight device
                                                  telemetry

  External data           REST/HTTP               Weather and external
                                                  service integration

  Database                PostgreSQL              Structured farm, device
                                                  and alert records

  Time-series             PostgreSQL initially    Historical sensor
                                                  observations at
                                                  prototype scale

  ML                      PyTorch / Hugging Face  Model loading and
                                                  inference, subject to
                                                  suitability

  Notifications           Firebase Cloud          Mobile push delivery
                          Messaging               

  Prototype dashboard     Streamlit               Internal monitoring and
                                                  demonstrations

  Packaging               Docker                  Repeatable development
                                                  and deployment
  -----------------------------------------------------------------------

The review must identify confirmed choices, proposals and items still
requiring tests. Do not add technologies merely to make the architecture
look sophisticated.

## 11. Non-functional requirements

### Reliability

-   Handle temporary internet loss and retry transient API/message
    failures.
-   Identify stale sensor readings and avoid treating them as current.
-   Log failed ingestion, inference and notification delivery.
-   Define behaviour when an external weather service is unavailable.

### Security and privacy

-   Authenticate users and devices.
-   Authorize access by farmer/farm ownership.
-   Protect credentials and API keys; never commit secrets to Git.
-   Restrict access to farm locations, personal details and uploaded
    images.
-   Define retention/deletion expectations for images and personal data.

### Data quality and traceability

-   Preserve source and timestamp information.
-   Validate units and plausible ranges.
-   Track model name/version and inference confidence.
-   Record the rule/model responsible for each alert.
-   Separate observed, external, calculated, simulated and predicted
    data.

### Usability

-   Use understandable language and avoid unexplained technical terms.
-   Show why an alert was generated.
-   Make severity clear without relying on colour alone.
-   Support acknowledgement and alert history.
-   Avoid repeated notifications for unchanged conditions.

### Extensibility

-   New modules must produce the common alert schema.
-   The mobile app should not need redesign for every new alert
    category.
-   Crop, soil and threshold configuration should be data-driven, not
    one global hard-coded value.

## 12. AI/model integration requirements

For every candidate pretrained model, record: - model name and
repository URL - intended task and supported classes -
training/evaluation dataset - reported metrics and test conditions -
license and permitted use - input size and preprocessing - inference
environment and resource needs - known limitations and
out-of-distribution risks - local validation plan using representative
field images

A pretrained model is not automatically suitable because it exists on
Hugging Face. Disease classification and weed detection are different
tasks. A plant-disease classifier must not be presented as a weed
detector.

For image outputs, define a low-confidence path: request another
photograph, mark the result uncertain, or route it for expert review. Do
not automatically recommend pesticides solely from a model class.

For soil nutrient identification, distinguish moisture/pH/EC sensing
from actual nutrient analysis. Nutrient recommendations require suitable
laboratory/test data and verified agronomic logic.

## 13. Acceptance criteria for the 2 January design review

The review package is complete when the team can demonstrate:

-   [ ] Problem statement grounded in the Kurinjipadi field-study
    findings.
-   [ ] Clear system boundary and list of users/external systems.
-   [ ] Agreed functional scope and explicit out-of-scope items.
-   [ ] High-level architecture diagram with five logical layers.
-   [ ] Low-level component diagram showing module responsibilities and
    interfaces.
-   [ ] Sensor-to-alert data-flow diagram.
-   [ ] Image-to-alert data-flow diagram.
-   [ ] Alert lifecycle diagram.
-   [ ] Deployment view showing phone, backend, database, broker and
    external services.
-   [ ] Standard observation schema.
-   [ ] Standard alert schema with one worked example.
-   [ ] Initial database ER diagram and entity descriptions.
-   [ ] Technology stack table with reasons and unresolved decisions.
-   [ ] Data-source/model reference register with links, access and
    license status.
-   [ ] Non-functional requirements for reliability, security, data
    quality, usability and extensibility.
-   [ ] Implementation phases and dependencies.
-   [ ] Risks, assumptions and open questions.
-   [ ] Clear distinction between first-demonstrator features and future
    modules.

**A diagram alone is not sufficient.** Each major component needs a
short description of its input, processing responsibility, output and
dependencies.

## 14. Proposed review agenda

1.  Confirm problem statement and field-study evidence.
2.  Confirm meaning and boundary of Unified Agri Alert.
3.  Review high-level architecture.
4.  Review low-level modules and data flows.
5.  Review observation and alert schemas.
6.  Review database entities and relationships.
7.  Review technology and external integration choices.
8.  Review AI feasibility, data availability and licensing.
9.  Confirm MVP priority and out-of-scope features.
10. Assign owners and dates for unresolved decisions.

## 15. Open decisions

  -----------------------------------------------------------------------
  Decision                Why it matters          Status
  ----------------------- ----------------------- -----------------------
  First crop and pilot    Determines              Open
  farm                    crop-specific rules and 
                          test data               

  First demonstrator      Controls implementation Open
  modules                 effort                  

  Fuel monitoring target  Determines              Open
  equipment               sensor/telemetry        
                          approach                

  Weather data provider   Determines coverage,    Open
                          access and update       
                          frequency               

  Available soil          Determines what can     Open
  measurements            actually be inferred    

  Disease/weed model      Depends on crop,        Open
  selection               classes, dataset and    
                          license                 

  Mobile language         Affects farmer          Open
  requirements            usability and UI        

  Connectivity            Affects buffering and   Open
  assumptions             retry design            

  Expert review workflow  Important for           Open
                          uncertain/high-impact   
                          advice                  

  Data ownership and      Important for farmer    Open
  retention               trust and privacy       
  -----------------------------------------------------------------------

## 16. Reference and originality policy

Use TNAU and other agricultural institutions as references for agronomic
information and advisories. Use Hugging Face model repositories as
candidates for evaluation, not automatic proof of suitability. Use
`kathiresan265/smart-agri-system` as an architectural learning
reference.

The team must independently define its requirements, architecture,
interfaces, implementation and documentation. Do not copy source code,
diagrams, text or model assets without checking license and attribution
requirements.

## 17. Definition of done

The 2 January deliverable is an internally reviewable architecture
package explaining **what the system will do, how components interact,
what data each component needs, what each produces, which decisions
remain open and how the first demonstrator will be built**.

It is not a claim that the complete platform has already been
implemented or validated in the field.
