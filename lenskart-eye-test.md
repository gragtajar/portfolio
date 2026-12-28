# From 34 Minutes to 8: Redesigning Lenskart's In-Store Eye Test Experience

> From 34 minutes to 8: How Rajat Garg redesigned Lenskart's in-store eye test experience, reducing wait times by 38% across 1600+ stores.

This is a Markdown copy of <https://rajatg.in/lenskart-eye-test.html>, made from the page itself for AI agents and other text readers. If the two ever differ, the page is right. Author: Rajat Garg.

- **Role:** Senior Product Designer
- **Company:** Lenskart
- **Platforms:** iPad, Mobile, TV
- **Year:** 2023

12 min read

![Lenskart eye test case study hero](https://rajatg.in/assets/lenskart/eye-test/eye-test-hero-bento-2000.webp)

## About the Project

### Problems at Store

#### Customer Problems

- Customers **waited an average of 34 mins at stores** from walking-in to receiving their prescriptions
- They **don't know the wait time upfront** which added to frustration

#### Store Staff Problems

- Struggled to **handle multiple customers during rush hours** (like weekend evenings), especially eye tests
- **No way to track or share wait times** with individual customers

### Impact Results

- **2.7% ↑** Store sales conversion increased
- **38% ↓** Eye test wait time reduced
- **0.25 ↑** Eye test rating increased

### Users

- **Customers**: Walk-in visitors who purchase eyeglasses at stores
- **Optometrists**: Medically certified professionals who conduct eye tests
- **Sales Associates**: Store staff who attend customers and drive sales

> **Who are Optometrists?**
>
> An optometrist is an eye care professional medically certified to examine vision conditions in human beings.
>
> Currently, nearly **2,000 optometrists** are enrolled with Lenskart across India.
>
> ![An optometrist in a Lenskart store's clinic](https://rajatg.in/assets/lenskart/eye-test/optom.png)
>
> *An optometrist in a Lenskart store's clinic*

### Timeline

- **April 2023**: Project started
- **August 2023**: Released v1.0

## User Flow

![End-to-end user flow: customer walk-in to prescription delivery](https://rajatg.in/assets/lenskart/eye-test/user-flow.png)

## Impact

Data measured in 3 weeks of Q2 2023

- **2.7% ↑** Sales conversion increased
- **38% ↓** Eye test wait time reduced (north-star)
- **0.25 ↑** Eye test rating increased

![Mumbai Saturday weekly trends](https://rajatg.in/assets/lenskart/eye-test/graph.png)

*Look closely at the numbers inside the dotted line*

![P90 wait time reduction from 34 to 21 minutes](https://rajatg.in/assets/lenskart/eye-test/graph-2.png)

*Eye test wait time reducing from 34 mins to 21 mins*

- Time taken in an eye test on average came down from **34 mins (Apr 2023)** to **21 mins (Nov 2023)**. In Sept 2025, it came down to **8.16 mins.**
- **72.34%** of eye tests happen in under 10 mins across all Lenskart stores.
- Sales conversion at stores went from **31.2% to 33.9%** in 3 weeks of Q2 2023.

> **Key Insight**
>
> ### How did token system & prescription automation lead to increased sales conversion?
>
> 78% customers walk-in to buy new eyeglasses and only 12% come just for an eye test. Since glasses are prescription-based, they have a medical need too.
>
> After this flow, store operations became smoother and less chaotic.
>
> - **Faster and accurate eye tests** mean customers spend less time inside clinic and more time shopping
> - Staff now have more time to sell and it's **easier to convince customers to buy when there's a change in their eye power**

### Customer's Benefit

Quick and accurate prescriptions let customers prioritise selecting eyeframes that fulfil their medical needs

### Business' Benefit

- Customers checking their eye power results in new or repeat purchases, boosting business growth
- Store ATV: **₹2,040**

### What Customers Posted on LinkedIn

On their own LinkedIn accounts, two years after v1.0

> **Customer Quote**
>
> > "A digital queue kept me updated."
>
> Govind Nair, after an eye test at Lenskart's Kammanahalli store. [Read Govind's post](https://www.linkedin.com/posts/govind-nair-615894165_lenskart-retail-omnichannel-ugcPost-7374028627434381312-5s4K), 17 September 2025

![Lenskart store TV showing the eye test queue, with token E41 for Govind](https://rajatg.in/assets/lenskart/eye-test/queue-tv-store.jpeg)

*Eye test queue on the store TV, showing token E41. Photo by Govind Nair*

#### The same visit, step by step

- **Check-in**: A registered phone number was enough for staff to see the customer's full Lenskart history on a tablet
- **Queue**: Token E41 showed on the store TV while an optometrist was being found
- **Prescription**: The report reached the customer's phone within seconds

#### Help over the phone

Gurudev Prasad called a nearby store when their son's spectacles broke two days before exams. Staff confirmed the last order on the call, and the new pair arrived the day after it was ordered online. [Read Gurudev's post](https://www.linkedin.com/posts/gurudevprasad_omnichannel-lenskart-brands-activity-7359500796410937344-uuJP), 8 August 2025

Peyush Bansal, Lenskart's CEO, replied to both posts.

## Research

### Why Redesign?

- **Customers prefer a fair, first-come-first-serve system**

  They expect to be served in the order they arrive. A transparent token queue builds trust
- **Eye test can be for someone other than the person giving number**

  Many walk in with family or friends. We should capture who the service is actually for, not just who shared their number
- **Optoms need the same walk-in queue**

  Optoms should see the same real-time queue as store staff to avoid confusion
- **Customers want live updates on their wait time**

  Providing status and wait-time updates helps reduce frustration
- **Inconsistent & non-adaptive UI**

  Legacy design language, inconsistent icons, small tap areas, and not usable in both iPad orientations

> **User Quote**
>
> > "Pata nahi kitna time aur lagega"
>
> "I have no idea how much longer this will take" - customer at a Lenskart store

### UX Audit of Old Flows

- Usability heuristic evaluation of **customer check-in flow** when they walk-in to store
- **Eye test customer list** used by optometrists

#### Principles used in UX audit

1. Match between the System and the Real World
2. Recognition rather than Recall
3. Consistency and Standards

#### Pain points

- **No Clear Ordering in Eye Test List**

  Optometrist struggles to determine which customer to attend first, causing confusion
- **No Clarity on Purpose of Visit**

  Staff request personal details (phone number etc) without explaining purpose, making customers feel it's only for marketing
- **Repetitive Data Entries**

  Frequent customers must provide their details on every visit leading to frustration
- **Lack of Search**

  Staff often re-enters customer details instead of searching leading to duplicate entries and an overwhelming list
- **Complex User Journeys**

  The system is not intuitive requiring training for staff to navigate by themselves

![UX audit annotations on old store flows](https://rajatg.in/assets/lenskart/eye-test/ux-audit.png)

### Benchmarking: Lenskart Store Visits

- Visited several Lenskart stores at **various times of the day**
- Engaged with customers and store staff through **candid conversations and impromptu interviews** to gather insights
- Analysed staff behaviour during peak and non-peak hours, supported by **CCTV footage analysis using Tango AI**

![On-site observation at a Lenskart store](https://rajatg.in/assets/lenskart/eye-test/store.png)

*From store visits*

![CCTV footage analysis using Tango AI](https://rajatg.in/assets/lenskart/eye-test/cctv.jpeg)

*Checked store's CCTV footages*

#### Observations

##### Positive takeaways

- Customers prefer a **quick check-in** with minimal questions
- Staff was already **comfortable using the check-in and optometrist apps** on iPad

##### Things to avoid

- Asking for a phone number **shouldn't feel like a marketing tactic**
- Avoid changing staff's existing flow. **Don't disrupt their current SOPs**

### Benchmarking: Other Brands' Stores, Offices & Airport

- Visited places like **McDonald's, KFC, airports and government offices** to understand customer flow operations
- Observed how different environments handle **queues, waiting times and service efficiency**

![Customer Kiosk at McDonald's](https://rajatg.in/assets/lenskart/eye-test/mcd.jpeg)

*Customer Kiosk at McDonald's*

![Token system at KFC](https://rajatg.in/assets/lenskart/eye-test/kfc.jpeg)

*Tokens system at KFC*

![Flight status at Airport](https://rajatg.in/assets/lenskart/eye-test/airport.webp)

*Flight status at Airport*

#### Observations

##### Positive takeaways

- **Queue system** should serve walk-ins on a first-come, first-served basis
- Customers want **live updates in-store** to avoid frustration while waiting
- iPad touch targets must be **large and clearly visible** since staff often operate them from a distance on tables
- **Airport-style displays** show status updates clearly and efficiently

##### Things to avoid

- Avoid **manual AR slip uploads and eye power entry**. It wastes a lot of time and burdens optometrists
- Don't assume the phone number belongs to the person getting eyes tested. Example: **parents give their own phone number for kid's eye test**

### Collating Insights & Affinity Mapping

![Affinity mapping session](https://rajatg.in/assets/lenskart/eye-test/affinity-1.png)

*Grouping insights on whiteboard*

![Feature priority matrix](https://rajatg.in/assets/lenskart/eye-test/affinity-2.jpeg)

*Created feature matrix with product manager*

- **Token system brings order to walk-ins**

  Token-based queue helps manage customer flow fairly and efficiently, reducing confusion and wait-time complaints
- **Primary & secondary profiles**

  Capturing both the person giving the number and the one getting the eyes tested ensures smooth check-ins for families and groups
- **Shared token visibility for optometrists**

  Showing the same token queue in the optometrist's app aligns the entire staff, enabling timely and predictable eye tests
- **Wireless prescription sync reduces manual work**

  Auto-syncing AR prescriptions via Wi-Fi adapters saves 5-7 minutes per test, freeing optometrists to focus more on patient

### Updating Design System

#### Added Variants for Tablet (iPad) and TV Interfaces

- `Title XL` in Typography
- `xl` variant for Button
- `lg` variant for Checkbox & Radio button
- Modal popup

## Wireframe Explorations

### 1. Purpose of Visit Screen

![Old Purpose of Visit screen with annotated issues](https://rajatg.in/assets/lenskart/eye-test/visit-purpose-old.png)

#### Identified main elements:

1. All purposes should be **visible in one glance** without any nesting
2. Customers mostly select **'eye test' and 'shopping'** as their purpose of visit, moving them to higher priority
3. UI design should be **eye-catchy**

![Wireframe explorations for Purpose of Visit](https://rajatg.in/assets/lenskart/eye-test/visit-purpose-wireframe.png)

#### Screen Divisions

![Screen division diagram showing interactive elements](https://rajatg.in/assets/lenskart/eye-test/visit-purpose-screen.png)

*Depicting interactive elements on screen*

#### Final Mockup

![Final Purpose of Visit screen mockup](https://rajatg.in/assets/lenskart/eye-test/visit-purpose-mockup.png)

#### Snapshot from Store

![Purpose of Visit screen deployed on iPad in store](https://rajatg.in/assets/lenskart/eye-test/visit-purpose-store.jpeg)

### 2. Token Screen

#### Inspirations

![Physical receipt inspiration for token design](https://rajatg.in/assets/lenskart/eye-test/token-inspiration.png)

*Got the idea of depicting token slip*

#### Identified main elements:

1. **Token number** with approximate waiting time (in minutes)
2. **Customer details** and their purpose of visit
3. **Date and time** of token generation (current time)
4. Area for showing **offers, customer incentives** etc.

#### Final Mockup

Video: [token-mockup.webm](https://rajatg.in/assets/lenskart/eye-test/token-mockup.webm) (first frame: https://rajatg.in/assets/lenskart/eye-test/token-mockup.png)

#### Snapshot from Store

![Token generated at store](https://rajatg.in/assets/lenskart/eye-test/token-store.jpeg)

*Token generated at store*

### 3. Customer's List for Eye Test

![Old customer list UI with annotated issues](https://rajatg.in/assets/lenskart/eye-test/epb-old.png)

#### Identified main elements:

1. Customer queue should be **sorted by token number**
2. **Next customer** for eye test should be clearly visible
3. Show upcoming customers as much as possible with **minimal scrolling**
4. Optometrist should see as much **customer info** as possible

![Customer list wireframe exploration](https://rajatg.in/assets/lenskart/eye-test/epb-wireframe.png)

#### Final Mockup

![Final customer list mockup](https://rajatg.in/assets/lenskart/eye-test/epb-mockup.png)

### 4. Automatic Prescription Retrieval

![Prescription retrieval evolution](https://rajatg.in/assets/lenskart/eye-test/rx-old.png)

#### Identified main elements:

1. Manual work of printing **AR slips**, uploading images and entering prescriptions was inefficient. We aimed to eliminate it

   ![Physical AR slips](https://rajatg.in/assets/lenskart/eye-test/ar-slip.jpeg)

   *Physical AR slips*
2. First, we introduced **Wi-Fi adapters and a desktop app** to sync AR prescriptions directly to the system
3. Version 2.0 let optometrists view all synced prescriptions and manually select the correct one. But this was still **time-consuming**
4. **Final solution:** Use a unique 4-digit code to map a customer's token to their AR prescription, showing only the right one instantly

#### Final Mockup

![Final prescription retrieval mockup with 4-digit code](https://rajatg.in/assets/lenskart/eye-test/rx-mockup.png)

## Important Decisions

### 1. Get Customer's Visit Purpose Before Mobile Number

![Comparison between the two flows](https://rajatg.in/assets/lenskart/eye-test/token-decision.png)

*Comparison between the two flows - Clear intent builds trust*

- Asking for a phone number upfront without context **makes it feel like a marketing tactic**
- **Insight:** Customers need to know *why* number is being asked and what comes next
- Asking the visit purpose *before* the phone number made customers **more comfortable and conversations smoother**

### 2. Customer Profile Selection

![Multiple profiles linked to one phone number](https://rajatg.in/assets/lenskart/eye-test/profiles.png)

*Multiple profiles linked to one phone number*

- Customer profiles were **not saved earlier**. Staff re-entered all info on every visit
- **Insight:** Often, one person (e.g. parent) gave their phone number for someone else's eye test (e.g. child)
- I suggested the concept of **customer profiling with primary and secondary profiles**

### 3. Prescription Syncing Desktop App

Patent pending

![Prescription syncing Windows desktop app](https://rajatg.in/assets/lenskart/eye-test/bifrost.png)

*Software to sync prescriptions from machines to Lenskart database via Wi-Fi adapters*

- AR machines are now connected via **Wi-Fi adapters** that relay info to a fixed IP address
- To sync prescription data with Lenskart's database, we needed an **app to listen to the IP**
- I designed a **Windows desktop app** (developed in-house) that receives and relays prescriptions wirelessly and securely

#### About Adapters:

- These Wi-Fi adapters **securely transfer recorded prescriptions** to a fixed IP address
- **Patent is pending** for these adapters

![Wi-Fi adapters connected with eye test machines](https://rajatg.in/assets/lenskart/eye-test/adapters.png)

*Wi-Fi adapters connected with eye test machines*

## Evolution

Looking back, there are things I'd approach differently. The initial rollout could have benefited from more A/B testing on the token screen layout. The prescription syncing solution, while effective, required hardware procurement that slowed adoption in some stores.

What came next: the system expanded to cover more store operations beyond eye tests. The token system became the backbone for all in-store customer management, and the design patterns established here were adopted across Lenskart's retail technology stack.

## Let's Talk

Rajat Garg, Human designer powered with AI

- [LinkedIn](https://linkedin.com/in/gragtajar)
- [GitHub](https://github.com/gragtajar)
- [Figma](https://www.figma.com/@gragtajar)
- [Download Resume](https://rajatg.in/resume.pdf?v=2026-12-18)
