<p align="center">
<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/hero-still.png" /><img src="assets/hero.png" width="100%" alt="Betül Pehlivan, Computer Engineering. A person with a lantern stands in a dark Gothic library; lightning briefly shows someone else behind the columns." /></picture>
<a href="#go-erasmus"><img src="assets/menu-erasmus.svg" width="33%" alt="Erasmus" /></a><a href="#go-projects"><img src="assets/menu-projects.svg" width="33%" alt="Projects" /></a><a href="#go-research"><img src="assets/menu-research.svg" width="33%" alt="Research" /></a>
</p>

I study computer engineering at Selçuk University, and I spent the summer of 2026 at the University of Szeged in Hungary as an Erasmus+ trainee.

Most of my projects begin with a question I can measure. Does a system really get faster when a thousand requests arrive at once? If tomorrow's gold price cannot be predicted, can its range be? I build something that answers the question, test it on data it has not seen, and write down what I find, including the attempts that failed.

That has taken me through three areas: **machine learning**, **backend systems** and **mobile apps**.

<a id="go-erasmus"></a><br/>

## Erasmus+ traineeship

<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/erasmus-still.png" /><img src="assets/erasmus.png" width="100%" alt="Szeged, Hungary, 17 June to 11 August 2026. A traveller with a suitcase faces the twin towers of the Votive Church at night." /></picture>

At the **University of Szeged** I worked on the **European Digital Identity (EUDI) Wallet**, the app the EU is building so that people can carry their ID on their phone.

- **Measuring it.** I wrote benchmarks in Kotlin for the two sides of the system: the issuer, which creates a digital ID, and the verifier, which checks it. Each was tested one request at a time and under parallel load.
- **Questioning the numbers.** The first results looked too good, so I traced the code step by step. The issuer test turned out to cover only its internal logic, without network, database or full cryptography. I documented that limit together with the results.
- **Changing the app.** The wallet only spoke English. I added a language screen to its settings, with Turkish, Hungarian and Arabic.

<a href="https://github.com/03betulpehlivan/eudi-wallet-performance-benchmark"><img src="assets/projects/eudi-wallet.svg" width="100%" alt="EUDI Wallet Performance Benchmark. Credentials issued per second: 145 one at a time, 30 with 100 at once, 434 with 500 at once, 707 with 1,000 at once." /></a>

<details>
<summary><b>Measurements</b></summary>
<br/>

| Issuing credentials | Requests | Average per request | Throughput |
| --- | ---: | ---: | ---: |
| One at a time | 100 | 6.89 ms | 145.23 req/s |
| In parallel | 100 | 33.71 ms | 29.66 req/s |
| In parallel | 500 | 2.30 ms | 434.04 req/s |
| In parallel | 1,000 | 1.41 ms | **706.78 req/s** |

More parallel requests did not simply mean more speed: 100 at once was slower than one at a time, 500 and above was much faster. The verifier reacted differently. With 100 parallel requests, handling a wallet's response took 52.89 ms on average instead of 29.59 ms.

</details>

**[Code and results](https://github.com/03betulpehlivan/eudi-wallet-performance-benchmark)** · **[Internship report (PDF)](https://github.com/03betulpehlivan/eudi-wallet-performance-benchmark/blob/main/EUDI-Wallet-Internship-Report.pdf)** · **[Video walkthroughs](https://youtube.com/playlist?list=PLF6-1Lk8E2tU)**

<a id="go-projects"></a><br/>

## Projects

<a href="https://03betulpehlivan.github.io/turkey-gold-price-forecast/"><img src="assets/projects/gold-compass.svg" width="100%" alt="Altın Pusulası, the Gold Compass. A live chart of the Turkish gram gold price with the forecast range for the next days. Not investment advice." /></a>

The first version tried to predict one exact price with a linear model, XGBoost and an LSTM. None of them clearly beat the simplest guess: tomorrow will look like today. How far the price will move is a different matter, and that can be predicted. So the system now gives a range, locks every forecast before the real price is known, and keeps the misses on record next to the hits.

<details>
<summary><b>Details</b></summary>
<br/>

- Sixteen methods competed on 2012–2022 data. ARIMA-GARCH won for one day ahead; combined with Amazon Chronos it won for three and five.
- Over 2023–2026, years it had not seen, the 80% ranges held on 77–84% of days and were 25–29% narrower than a fixed-width baseline.
- Since 21 October 2026 every forecast is recorded before the outcome is known.

**[Live site](https://03betulpehlivan.github.io/turkey-gold-price-forecast/)** · **[Code](https://github.com/03betulpehlivan/turkey-gold-price-forecast)** · Student project, not investment advice.

</details>

<br/>

<a href="https://github.com/03betulpehlivan/breast-cancer-histopathology-classification"><img src="assets/projects/breast-cancer.svg" width="100%" alt="Breast Cancer Histopathology. ViT, Swin and ConvNeXt features fused into one decision. 91.46% test accuracy, 96.82% ROC-AUC on 4,974 held-out images." /></a>

Each network reads the same tissue in its own way: ViT looks at the whole image at once, Swin at neighbouring regions, ConvNeXt at texture. I joined what they see and trained two different classifiers on top. Their accuracy came out almost equal, 91.46% and 91.42%, which suggests that the combined features matter more than the classifier that reads them.

<details>
<summary><b>Details</b></summary>
<br/>

| Test set, 4,974 images | Fusion MLP | RBF-SVM |
| --- | ---: | ---: |
| Accuracy | **91.46%** | 91.42% |
| F1-score | 91.42% | **91.47%** |
| ROC-AUC | **96.82%** | 95.26% |

**[Code](https://github.com/03betulpehlivan/breast-cancer-histopathology-classification)**, with Grad-CAM utilities and a Streamlit demo.

</details>

<br/>

<a href="https://github.com/03betulpehlivan/WedSync"><img src="assets/projects/wedsync.svg" width="100%" alt="WedSync. A guest scans a QR code, a photo flies from the phone, is approved by the hosts and appears live on the venue screen." /></a>

Wedding guests do not want to install an app, and hosts do not want a surprise on the big screen. WedSync is built around those two facts. Guests only scan a code, and no photo is shown until a host approves it. After that it reaches the screen over a live connection, without anyone refreshing a page.

<details>
<summary><b>Details</b></summary>
<br/>

1. A guest scans the QR code, picks a photo and can add a message.
2. The server checks the file's real signature, not just its name, and resizes the image.
3. The photo waits as unapproved, and the host's panel is notified at once.
4. On approval, SignalR sends it to the venue screen. On rejection, the guest is told and the entry is removed.

**[Code](https://github.com/03betulpehlivan/WedSync)**

</details>

<br/>

<a href="https://github.com/03betulpehlivan/Roastify"><img src="assets/projects/roastify.svg" width="100%" alt="Roastify. A phone scans a marble bust over open flames while a theatre mask changes mood and the Style, Aura and Vibe scores move." /></a>

It looks like a joke, but there is a complete product underneath: sign-in, photo compression on the phone, a cloud function that keeps the AI key out of the app, and a public feed where people react to each other's results.

<details>
<summary><b>Details</b></summary>
<br/>

- More than 20 personas, or one you write yourself.
- Battle mode compares two photos on Style, Aura and Vibe, then names a winner.
- Every request carries Firebase App Check and Auth tokens to a Cloud Function, and only that function talks to Gemini.
- Photos are compressed on the phone to under 90 KB before they are sent.

**[Code](https://github.com/03betulpehlivan/Roastify)**

</details>

<br/>

<a href="https://github.com/03betulpehlivan/turinglab-betulpehlivan"><img src="assets/projects/turinglab.svg" width="100%" alt="TuringLab. A Turing machine moves along its tape and increments a binary number, step by step." /></a>

A tape, a head and a table of rules are enough to describe anything a computer can do. TuringLab lets you write that table as a small text file, run it, and follow every step the machine takes.

<details>
<summary><b>Details</b></summary>
<br/>

Runs are recorded step by step and can be exported as PNG frames or an animated GIF. Single-tape and multi-tape machines are supported, with a timeout for the ones that never halt.

**[Code](https://github.com/03betulpehlivan/turinglab-betulpehlivan)**

</details>

<a id="go-research"></a><br/>

## Research and team work

<a href="https://github.com/03betulpehlivan/tubitak-2209-thyroid-prediction"><img src="assets/projects/thyroid-risk.svg" width="100%" alt="Radiation exposure and thyroid cancer risk, a TÜBİTAK 2209-A student research project. My part was planning, and collecting, cleaning and preparing the data." /></a>

CT scans save lives, but each one adds a dose of radiation. This student project, supported by **TÜBİTAK 2209-A**, estimates a patient's thyroid cancer risk from dose, age at exposure and medical history. In the team I handled the requirements and planning, and the data: collecting it, cleaning it and preparing it for the models.

<br/>

<a href="https://github.com/03betulpehlivan/iklim-buyuk-veri-analizi"><img src="assets/projects/climate.svg" width="100%" alt="Climate big data analysis, 1995 to 2025. My part was cleaning and quality control: 24,026,971 rows in, 23,983,762 clean rows out." /></a>

Raw weather archives are full of quiet mistakes: a sensor that repeats one value for weeks, a daily minimum above the maximum, air with 0% humidity. I checked **24 million rows** for them. Impossible values were removed. Extreme ones were only marked, because an outlier can be a broken sensor, but it can also be a real heatwave.

<br/>

## Tools

<img src="assets/projects/tools.svg" width="100%" alt="How much I use what. Python makes up most of my code, followed by Dart, C#, JavaScript and Kotlin. Frameworks by project: PyTorch, timm, scikit-learn and XGBoost for machine learning; pandas, NumPy, PyArrow and Spark for data; ASP.NET Core, SignalR, FastAPI and Spring Boot for backends; SQL Server, EF Core and Firestore for databases; Flutter, BLoC, Firebase and Android for mobile; Docker, HAProxy and GitHub Actions for operations." />

<br/>

<a href="https://github.com/03betulpehlivan?tab=repositories"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/exit-still.png" /><img src="assets/exit.png" width="100%" alt="An iron-bound door opens slowly, like the doors in old horror games. Someone is standing at the end of the corridor. The door leads to all my repositories." /></picture></a>
