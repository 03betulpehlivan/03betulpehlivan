<div align="center">

<img src="assets/header.svg" alt="Betül Pehlivan, Computer Engineer. Data and machine learning." width="100%" />

<img src="https://readme-typing-svg.demolab.com?font=Cormorant+Garamond&weight=500&size=21&duration=3500&pause=1400&color=C6A56B&center=true&vCenter=true&width=640&height=40&lines=%E2%80%9CWe+are+what+we+repeatedly+do.%E2%80%9D;Turning+curiosity+into+insight,+one+discovery+at+a+time.;Building+with+purpose,+learning+with+every+discovery.;Building+quiet+systems+that+work+beautifully." alt="Rotating quotes" />

<br/>

<img src="assets/tags.svg" width="654" alt="Computer Engineering, Machine Learning, Data Analysis, Erasmus+ Hungary" />

</div>

<h3 align="center"><img src="assets/titles/prologue.svg" width="520" alt="Prologue" /></h3>

I am a Computer Engineering student, and I like projects that begin with a question I can measure. How fast is a system really? How far can a price move? How much of a dataset can I trust?

<a href="https://github.com/03betulpehlivan/eudi-wallet-performance-benchmark"><img src="assets/erasmus.svg" width="100%" alt="Erasmus+ traineeship at the University of Szeged, Hungary. A digital identity card travels from Türkiye to Szeged, where the cathedral stands by the river under a ring of twelve stars." /></a>

<h3 align="center"><img src="assets/titles/projects.svg" width="520" alt="Projects" /></h3>

<a href="https://github.com/03betulpehlivan/eudi-wallet-performance-benchmark"><img src="assets/projects/eudi-wallet.svg" width="100%" alt="EUDI Wallet Performance Benchmark. Credentials issued per second: 145 one at a time, 30 with 100 at once, 434 with 500 at once, 707 with 1,000 at once." /></a>

My Erasmus+ traineeship project at the University of Szeged. The EUDI Wallet is the app the EU is building so that people can carry their ID on their phone. I measured how fast digital IDs can be issued and checked.

- **Tests:** Kotlin benchmarks for issuing and verifying, one request at a time and in parallel
- **Finding:** more requests at once did not always mean more speed: 100 were slower than one at a time, 1,000 were the fastest
- **Limits:** the issuer test covers internal logic only, without network or database, and I documented that with the results
- **In the app:** I added a language screen with Turkish, Hungarian and Arabic

<b><a href="https://github.com/03betulpehlivan/eudi-wallet-performance-benchmark">View the code</a> · <a href="https://github.com/03betulpehlivan/eudi-wallet-performance-benchmark/blob/main/EUDI-Wallet-Internship-Report.pdf">Read the report</a> · <a href="https://youtube.com/playlist?list=PLF6-1Lk8E2tU">Watch the videos</a></b>

<br/>

<a href="https://03betulpehlivan.github.io/turkey-gold-price-forecast/"><img src="assets/projects/gold-forecast.svg" width="100%" alt="Altın Pusulası, Turkey Gold Price Forecast. A live chart of the Turkish gram gold price with the forecast range for the next days. Not investment advice." /></a>

Forecasts a price range for Turkish gram gold for the next one, three and five business days. My first models tried to guess one exact price and could not clearly beat "the same as today", so I changed the question to how far the price may move.

- **Method:** 16 methods compared; ARIMA-GARCH came first for one day, and its combination with Amazon Chronos for three and five
- **Test:** on 2023–2026 data it had not seen, the 80% ranges held on 77–84% of days
- **Live:** every forecast is saved before the real price is known, so the misses stay visible too

<b><a href="https://03betulpehlivan.github.io/turkey-gold-price-forecast/">Open the live site</a> · <a href="https://github.com/03betulpehlivan/turkey-gold-price-forecast">View the code</a> · Not investment advice</b>

<br/>

<a href="https://github.com/03betulpehlivan/iklim-buyuk-veri-analizi"><img src="assets/projects/climate.svg" width="100%" alt="Climate Data, Türkiye and Europe, 1995 to 2025. One coloured stripe per year shows Türkiye getting warmer, and a light passes over the records, removes errors, fills short gaps and marks forecasts." /></a>

A course project by a team of four. We used 24 million daily weather records from 35 countries to see how the climate changed in 31 years. I was responsible for data cleaning and quality control, the step that every later result depends on.

- **My part:** I looked for impossible values, stuck sensors and duplicate stations. Clear errors were removed and doubtful values were only marked, so 99.8% of the rows were kept
- **What I found:** from 2021 on, 44–56% of the values were weather forecasts, not measurements. Without a mark, this change could be mistaken for a change in the climate
- **What the clean data showed:** all five regions were warmer in 2021–2025 than in 1995–2014, Türkiye by 1.12 °C
- **What came next:** my teammates analysed the data with Spark and trained a model that catches 63% of extremely hot days one day ahead

<b><a href="https://github.com/03betulpehlivan/iklim-buyuk-veri-analizi">View the code</a> · <a href="https://github.com/03betulpehlivan/iklim-buyuk-veri-analizi/blob/main/02_veri_temizleme/veri_kalite_raporu.md">Read my data quality report</a> · <a href="https://github.com/03betulpehlivan/iklim-buyuk-veri-analizi/blob/main/sunum/Proje11_Grup_Sunumu.pdf">See the team's slides</a> (in Turkish)</b>

<br/>

<a href="https://github.com/03betulpehlivan/breast-cancer-histopathology-classification"><img src="assets/projects/breast-cancer.svg" width="100%" alt="Breast Cancer Histopathology. A tissue image is read patch by patch while ViT, Swin and ConvNeXt features are joined into one decision. 91.46% test accuracy, 96.82% ROC-AUC on 4,974 held-out images." /></a>

Looks at microscope images of breast tissue and decides whether invasive ductal carcinoma is present. Three vision networks read each image in a different way, and I join what they see before the final decision.

- **Models:** ViT, Swin and ConvNeXt, with two classifiers compared on the joined features: a neural network and an SVM
- **Result:** 91.46% accuracy on 4,974 test images the models had never seen
- **Extras:** Grad-CAM tools to see where a model looks, and a Streamlit demo

<b><a href="https://github.com/03betulpehlivan/breast-cancer-histopathology-classification">View the code</a></b>

<br/>

<a href="https://github.com/03betulpehlivan/WedSync"><img src="assets/projects/wedsync.svg" width="100%" alt="WedSync. A guest scans a QR code, a photo flies from the phone, is approved by the hosts and appears live on the venue screen." /></a>

A live photo wall for weddings and events. Guests scan a QR code and send a photo with a message, the hosts approve or reject it, and approved photos appear on the venue screen right away.

- **Real time:** SignalR connects the guests, the hosts' panel and the slideshow
- **Safety:** the server checks what each file really is, resizes it, and shows nothing without approval
- **Built with:** ASP.NET Core 8, EF Core and SQL Server

<b><a href="https://github.com/03betulpehlivan/WedSync">View the code</a></b>

<br/>

<a href="https://github.com/03betulpehlivan/Roastify"><img src="assets/projects/roastify.svg" width="100%" alt="Roastify. A phone scans a portrait over open flames while a theatre mask changes mood and the Style, Aura and Vibe scores move." /></a>

A Flutter app in which an AI jokes about your photo in the voice of the character you choose. Behind the joke there is a full product, with sign-in, a public feed and a history that works offline.

- **Modes:** more than 20 characters or one you write yourself, and a battle mode that scores two photos
- **Security:** the app never holds the AI key; a Firebase Cloud Function checks each request and talks to Gemini
- **Speed:** photos are compressed on the phone to under 90 KB before they are sent

<b><a href="https://github.com/03betulpehlivan/Roastify">View the code</a></b>

<br/>

<a href="https://github.com/03betulpehlivan/turinglab-betulpehlivan"><img src="assets/projects/turinglab.svg" width="100%" alt="TuringLab. A Turing machine moves along its tape and increments a binary number, step by step." /></a>

A simulator for Turing machines, the simple model that describes what a computer can and cannot do. You write a machine as a small YAML file, run it, and follow every step on the tape.

- **Machines:** one tape or several, with a timeout for the ones that never halt
- **Output:** the full step history, saved as images or an animated GIF
- **Quality:** tested with pytest

<b><a href="https://github.com/03betulpehlivan/turinglab-betulpehlivan">View the code</a></b>

<h3 align="center"><img src="assets/titles/contributions.svg" width="520" alt="Contributions" /></h3>

<a href="https://github.com/EnesKaraca44/bist30-portfoy-optimizasyonu"><img src="assets/projects/portfoyoptim.svg" width="100%" alt="PortföyOptim, a KaracaCode product by Enes Karaca. Thirty bars are sorted and the first eight turn gold, then the real result of every finished forecast appears, gold when the portfolio was ahead of the BIST 30 index and red when it was behind. Not investment advice." /></a>

**PortföyOptim** is a [KaracaCode](https://karacacode.com/tr) product by [Enes Karaca](https://github.com/EnesKaraca44). Every week it makes new forecasts for the 30 stocks of the BIST 30 index. I contributed to the live website, its automated updates and the public record of its results.

<b><a href="https://github.com/EnesKaraca44/bist30-portfoy-optimizasyonu">View Enes's project</a> · <a href="https://eneskaraca44.github.io/bist30-portfoy-optimizasyonu/">Open the live site</a> · Not investment advice</b>

<h3 align="center"><img src="assets/titles/languages-and-tools.svg" width="520" alt="Languages &amp; Tools" /></h3>

<p align="center">
  <img src="assets/galaxy.svg" width="100%" alt="My languages as planets in a turning galaxy, sized by their share of my code, led by Python. Python has the moons PyTorch, pandas and Spark; C# has ASP.NET Core; Dart has Flutter; JavaScript has Firebase; Kotlin has Spring Boot and Docker. Git goes round the centre." />
</p>

<div align="center">
  <img src="assets/divider.svg" width="100%" alt="" />
</div>

<div align="center">

<a href="https://github.com/03betulpehlivan">
  <img src="https://img.shields.io/badge/Enter_the_Library-75464B?style=for-the-badge&logo=github&logoColor=F3E9D7&labelColor=18251C" alt="Explore my GitHub repositories" />
</a>

<br/>

<img src="assets/footer.svg" alt="A night train crosses a stone viaduct. Behind it a clock tower and the cathedral of Szeged stand under the moon and the Milky Way." width="100%" />

</div>
