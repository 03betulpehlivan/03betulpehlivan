<div align="center">

<a href="#the-collection"><img src="assets/hero.svg" width="100%" alt="Betül Pehlivan. Computer Engineering, Data, Machine Learning. An animated library at night, with floating candles, a cat on the window ledge and tonight's real moon." /></a>

<img src="assets/quill.svg" width="100%" alt="A quill writes: We are what we repeatedly do. Turning curiosity into insight, one discovery at a time. Building with purpose, learning with every discovery. Building quiet systems that work beautifully." />

<br/>

<img src="https://img.shields.io/badge/Computer_Engineering-18251C?style=flat-square&labelColor=0D1117&color=71836A" alt="Computer Engineering" />
<img src="https://img.shields.io/badge/Machine_Learning-18251C?style=flat-square&labelColor=0D1117&color=C6A56B" alt="Machine Learning" />
<img src="https://img.shields.io/badge/Data_Analysis-18251C?style=flat-square&labelColor=0D1117&color=75464B" alt="Data Analysis" />
<img src="https://img.shields.io/badge/Erasmus%2B_Hungary-18251C?style=flat-square&labelColor=0D1117&color=71836A" alt="Erasmus+ Hungary" />

</div>

<h2 align="center">✦ Prologue ✦</h2>

<p align="center">
  <i>A Computer Engineering student who finds beauty in clean architecture,<br/>
  quiet data, and models that learn from the dark.</i>
</p>

<p align="center">
  During my <b>Erasmus+ traineeship at the University of Szeged</b> in Hungary,<br/>
  I studied the performance of selected <b>European Digital Identity (EUDI) Wallet</b> workflows —<br/>
  measuring latency the way a scholar measures time: patiently, and with great attention to detail.
</p>

<a id="the-collection"></a>

<img src="assets/divider.svg" width="100%" alt="" />

<h2 align="center">☾ The Collection ☾</h2>

<p align="center"><sub><i>Touch a spine to open that book. The candles and the cat are doors, too.</i></sub></p>

<p align="center"><a href="#light-a-candle"><img src="assets/shelf/left.svg" width="12.4%" alt="Candles: go to the visitors' altar" /></a><a href="#volume-1"><img src="assets/shelf/1.svg" width="12.4%" alt="Volume I: Breast Cancer Histopathology" /></a><a href="#volume-2"><img src="assets/shelf/2.svg" width="12.4%" alt="Volume II: EUDI Wallet Performance Benchmark" /></a><a href="#volume-3"><img src="assets/shelf/3.svg" width="12.4%" alt="Volume III: Altın Pusulası, the Gold Compass" /></a><a href="#volume-4"><img src="assets/shelf/4.svg" width="12.4%" alt="Volume IV: WedSync" /></a><a href="#volume-5"><img src="assets/shelf/5.svg" width="12.4%" alt="Volume V: Roastify" /></a><a href="#volume-6"><img src="assets/shelf/6.svg" width="12.4%" alt="Volume VI: TuringLab" /></a><a href="#hidden-shelf"><img src="assets/shelf/right.svg" width="12.4%" alt="The library cat: go to the hidden shelf" /></a></p>

<a id="volume-1"></a><br/><br/>

<a href="https://github.com/03betulpehlivan/breast-cancer-histopathology-classification"><img src="assets/volumes/1-breast-cancer.svg" width="100%" alt="Volume I, Breast Cancer Histopathology. ViT, Swin and ConvNeXt features fused into one decision. 91.46% test accuracy, 96.82% ROC-AUC on 4,974 held-out images." /></a>

<details>
<summary><b>Open Volume I</b> · how three networks reach one decision</summary>
<br/>

ViT sees the whole patch at once, Swin looks through shifted windows, and ConvNeXt reads texture. Their features are joined and classified twice: by an end-to-end MLP head and by a separate RBF-SVM.

| Held-out test set (4,974 images) | Fusion MLP | RBF-SVM |
| --- | ---: | ---: |
| Accuracy | **91.46%** | 91.42% |
| F1-score | 91.42% | **91.47%** |
| ROC-AUC | **96.82%** | 95.26% |

The repository also includes Grad-CAM utilities and a Streamlit app for trying the model on an image.

<a href="https://github.com/03betulpehlivan/breast-cancer-histopathology-classification"><b>Read the repository →</b></a>

</details>

<a id="volume-2"></a><br/><br/>

<a href="https://github.com/03betulpehlivan/eudi-wallet-performance-benchmark"><img src="assets/volumes/2-eudi-wallet.svg" width="100%" alt="Volume II, EUDI Wallet Performance Benchmark. Credentials issued per second: 145 one at a time, 30 with 100 at once, 434 with 500 at once, 707 with 1,000 at once." /></a>

<details>
<summary><b>Open Volume II</b> · why more at once was first slower, then faster</summary>
<br/>

| Issuance mode | Requests | Average per request | Throughput |
| --- | ---: | ---: | ---: |
| Sequential | 100 | 6.89 ms | 145.23 req/s |
| Parallel | 100 | 33.71 ms | 29.66 req/s |
| Parallel | 500 | 2.30 ms | 434.04 req/s |
| Parallel | 1,000 | 1.41 ms | **706.78 req/s** |

Concurrency is not free. At 100 parallel requests its overhead cost more than it gave back; at 500 and above it paid off. The verifier behaved differently and slowed down under load, which is written up in the repository as well.

<a href="https://github.com/03betulpehlivan/eudi-wallet-performance-benchmark"><b>Read the repository →</b></a>

</details>

<a id="volume-3"></a><br/><br/>

<a href="https://03betulpehlivan.github.io/turkey-gold-price-forecast/"><img src="assets/volumes/3-gold-compass.svg" width="100%" alt="Volume III, Altın Pusulası, the Gold Compass. A live chart of the Turkish gram gold price with the forecast range for the next days, redrawn every day. Not investment advice." /></a>

<details>
<summary><b>Open Volume III</b> · a forecast that keeps its own report card</summary>
<br/>

The chart above is live: it is redrawn every evening from the project's own forecasts.

- **Sixteen methods competed** on 2012–2022 data. ARIMA-GARCH won for one day ahead; ARIMA-GARCH combined with Amazon Chronos won for three and five.
- **Tested on years it had not seen.** Over 2023–2026 the 80% ranges held on 77–84% of days, while being 25–29% narrower than a fixed-width baseline.
- **No hindsight.** Since 21 October 2026 each forecast is recorded before the outcome is known.

This is a student project, not investment advice.

<a href="https://03betulpehlivan.github.io/turkey-gold-price-forecast/"><b>Visit the live site →</b></a> &nbsp;·&nbsp; <a href="https://github.com/03betulpehlivan/turkey-gold-price-forecast"><b>Read the repository →</b></a>

</details>

<a id="volume-4"></a><br/><br/>

<a href="https://github.com/03betulpehlivan/WedSync"><img src="assets/volumes/4-wedsync.svg" width="100%" alt="Volume IV, WedSync. A guest scans a QR code, a photo flies from the phone, is approved by the hosts and appears live on the venue screen." /></a>

<details>
<summary><b>Open Volume IV</b> · from a guest's phone to the big screen</summary>
<br/>

1. A guest scans the QR code and picks a photo. There is nothing to install.
2. The server checks the file's real signature, not just its name, then resizes it.
3. The hosts approve or reject it from a live moderation panel.
4. SignalR sends it to the venue screen the moment it is approved.

<a href="https://github.com/03betulpehlivan/WedSync"><b>Read the repository →</b></a>

</details>

<a id="volume-5"></a><br/><br/>

<a href="https://github.com/03betulpehlivan/Roastify"><img src="assets/volumes/5-roastify.svg" width="100%" alt="Volume V, Roastify. A phone scans a portrait over open flames while a theatre mask changes mood and the Style, Aura and Vibe scores move." /></a>

<details>
<summary><b>Open Volume V</b> · a comedian with a security team</summary>
<br/>

- **More than 20 personas**, or one you invent yourself, each with its own voice.
- **Battle mode** compares two photos on Style, Aura and Vibe, then names a winner.
- **No secrets in the app.** Requests carry Firebase App Check and Auth tokens to a Cloud Function, and only that function talks to Gemini.
- **Small uploads.** Photos are compressed on the phone to under 90 KB before they leave it.

<a href="https://github.com/03betulpehlivan/Roastify"><b>Read the repository →</b></a>

</details>

<a id="volume-6"></a><br/><br/>

<a href="https://github.com/03betulpehlivan/turinglab-betulpehlivan"><img src="assets/volumes/6-turinglab.svg" width="100%" alt="Volume VI, TuringLab. A Turing machine moves along its tape and increments a binary number, step by step." /></a>

<details>
<summary><b>Open Volume VI</b> · the oldest computer in the library</summary>
<br/>

Machines are described in YAML, run step by step with a full history, and can be exported as PNG frames or an animated GIF. Single-tape and multi-tape machines are supported, with a timeout for the ones that never halt.

The machine in the picture is a real run, computed when the picture is drawn: it scans right, carries the one, returns, and starts again.

<a href="https://github.com/03betulpehlivan/turinglab-betulpehlivan"><b>Read the repository →</b></a>

</details>

<a id="hidden-shelf"></a><br/><br/>

<details>
<summary>🐈‍⬛ <b>The hidden shelf</b> · <i>you followed the cat</i></summary>
<br/>

Works written together with others:

- **[Radiation Exposure and Thyroid Cancer Risk](https://github.com/03betulpehlivan/tubitak-2209-thyroid-prediction)**, a research project supported by the **TÜBİTAK 2209-A** programme for university students. I worked on requirement analysis, planning, and collecting, cleaning and preparing the data.
- **[Climate Big Data Analysis](https://github.com/03betulpehlivan/iklim-buyuk-veri-analizi)**, 31 years of daily weather from 35 countries. My part was cleaning and quality control of **24 million rows**.

</details>

<img src="assets/divider.svg" width="100%" alt="" />

<h2 align="center">⚗ The Alchemist's Toolkit ⚗</h2>

<img src="assets/flasks.svg" width="100%" alt="Animated flasks showing the share of each programming language in my public repositories. Python leads." />

<br/><br/>

<p align="center">
  <img src="https://img.shields.io/badge/Python-283B2D?style=flat-square&logo=python&logoColor=F3E9D7&labelColor=18251C" alt="Python" />
  <img src="https://img.shields.io/badge/C%23-283B2D?style=flat-square&logo=csharp&logoColor=F3E9D7&labelColor=18251C" alt="C#" />
  <img src="https://img.shields.io/badge/Kotlin-283B2D?style=flat-square&logo=kotlin&logoColor=F3E9D7&labelColor=18251C" alt="Kotlin" />
  <img src="https://img.shields.io/badge/Dart-283B2D?style=flat-square&logo=dart&logoColor=F3E9D7&labelColor=18251C" alt="Dart" />
  <img src="https://img.shields.io/badge/ASP.NET_Core-283B2D?style=flat-square&logo=dotnet&logoColor=F3E9D7&labelColor=18251C" alt="ASP.NET Core" />
  <img src="https://img.shields.io/badge/Flutter-283B2D?style=flat-square&logo=flutter&logoColor=F3E9D7&labelColor=18251C" alt="Flutter" />
  <img src="https://img.shields.io/badge/Spring_Boot-283B2D?style=flat-square&logo=springboot&logoColor=F3E9D7&labelColor=18251C" alt="Spring Boot" />
  <img src="https://img.shields.io/badge/PyTorch-283B2D?style=flat-square&logo=pytorch&logoColor=F3E9D7&labelColor=18251C" alt="PyTorch" />
  <img src="https://img.shields.io/badge/Firebase-283B2D?style=flat-square&logo=firebase&logoColor=F3E9D7&labelColor=18251C" alt="Firebase" />
  <img src="https://img.shields.io/badge/Docker-283B2D?style=flat-square&logo=docker&logoColor=F3E9D7&labelColor=18251C" alt="Docker" />
  <img src="https://img.shields.io/badge/Git-283B2D?style=flat-square&logo=git&logoColor=F3E9D7&labelColor=18251C" alt="Git" />
</p>

<img src="assets/divider.svg" width="100%" alt="" />

<h2 align="center">❦ Tonight in the Library ❦</h2>

<a href="https://github.com/03betulpehlivan?tab=repositories"><img src="assets/almanac.svg" width="100%" alt="Library almanac, redrawn every day: tonight's moon phase, my most recently updated repositories, and a Latin motto of the day." /></a>

<br/><br/>

<p align="center"><sub>☽ <i>currently reading</i> ☽</sub></p>

<table align="center">
  <tr>
    <td align="center" width="33%" valign="top">
      <b>I. Intelligent Systems</b><br/>
      <sub><i>Machine learning, model evaluation,<br/>and data-driven insights.</i></sub>
    </td>
    <td align="center" width="33%" valign="top">
      <b>II. Software Engineering</b><br/>
      <sub><i>APIs, backend systems, performance,<br/>and reliable architecture.</i></sub>
    </td>
    <td align="center" width="33%" valign="top">
      <b>III. Building &amp; Learning</b><br/>
      <sub><i>Useful projects, and learning<br/>through experimentation.</i></sub>
    </td>
  </tr>
</table>

<a id="light-a-candle"></a>

<img src="assets/divider.svg" width="100%" alt="" />

<h2 align="center">🕯 Leave a Light 🕯</h2>

<img src="assets/candles.svg" width="100%" alt="An altar of candles lit by visitors, each with the visitor's GitHub name." />

<p align="center">
  Choose a flame, press <b>Create</b>, and a candle with your GitHub name will burn here a few minutes later.
</p>

<p align="center">
  <a href="https://github.com/03betulpehlivan/03betulpehlivan/issues/new?title=candle%3A+gold&body=Press+Create+to+light+your+candle.+Your+GitHub+username+will+appear+on+the+altar."><img src="assets/candle-gold.svg" width="24%" alt="Light a gold candle" /></a>
  <a href="https://github.com/03betulpehlivan/03betulpehlivan/issues/new?title=candle%3A+rose&body=Press+Create+to+light+your+candle.+Your+GitHub+username+will+appear+on+the+altar."><img src="assets/candle-rose.svg" width="24%" alt="Light a rose candle" /></a>
  <a href="https://github.com/03betulpehlivan/03betulpehlivan/issues/new?title=candle%3A+sage&body=Press+Create+to+light+your+candle.+Your+GitHub+username+will+appear+on+the+altar."><img src="assets/candle-sage.svg" width="24%" alt="Light a sage candle" /></a>
</p>

<details>
<summary><sub>How does this library work?</sub></summary>
<br/>

Every picture is an SVG drawn by [a few Python scripts](scripts) that use only the standard library. [A GitHub Action](.github/workflows/library.yml) redraws them each evening and whenever someone lights a candle:

- the **moon** is in its real phase, and the weather outside the window follows the season;
- the **gold chart** comes from the project's live forecasts;
- the **flasks** and the **almanac** come from my public repositories.

If your system asks for reduced motion, the library stands still.

</details>

<br/>

<img src="assets/footer.svg" width="100%" alt="Finis coronat opus: the end crowns the work. The cat has fallen asleep beside the last candle." />
