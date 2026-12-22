## Hi, I'm Martin 👋

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/intro-dark.svg">
  <img width="100%" src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/intro-light.svg" alt="I work on robots that find their way, models that describe photos and apps that run in the cloud.">
</picture>
</p>

I study at the Faculty of Electrical Engineering and Informatics of the Technical University of Košice. My projects fall into three areas:

<table>
  <tr>
    <td width="33%" align="center" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/area-learning-dark.svg">
        <img width="260" src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/area-learning-light.svg" alt="Machine learning">
      </picture>
      <br>
      Computer vision, language models and data mining
      <br><br>
      🦩 <a href="#-bp-flamingo">bp-flamingo</a><br>
      📚 <a href="#-narrative-story-similarity">narrative-story-similarity</a><br>
      💳 <a href="#-paysim-fraud-detection">paysim-fraud-detection</a>
      <br>
    </td>
    <td width="33%" align="center" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/area-robotics-dark.svg">
        <img width="260" src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/area-robotics-light.svg" alt="Robotics">
      </picture>
      <br>
      Navigation and mapping with cameras
      <br><br>
      🤖 <a href="#-omni_nav360">omni_nav360</a>
      <br>
    </td>
    <td width="33%" align="center" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/area-web-dark.svg">
        <img width="260" src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/area-web-light.svg" alt="Web and cloud">
      </picture>
      <br>
      Web applications, from the database to deployment
      <br><br>
      🛬 <a href="#-skydesk">skydesk</a><br>
      🚗 <a href="#-autocena">autocena</a>
      <br>
    </td>
  </tr>
</table>

## Projects

### 🤖 [omni_nav360](https://github.com/Milmonk/omni_nav360)

**A robot that finds its way using only cameras** · team of two

<p>
<a href="https://github.com/Milmonk/omni_nav360">
  <picture>
    <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/omninav-dark-still.webp">
    <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/omninav-light-still.webp">
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/omninav-dark.webp">
    <img width="100%" src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/omninav-light.webp" alt="One run seen three ways: the map the robot builds, its 360 degree camera image with the detected floor edge, and the simulated room full of furniture.">
  </picture>
</a>
</p>

Four cameras are stitched into a 360° panorama. The robot finds the floor in it, builds a map and replans its path with A\* as it drives, with no LiDAR or depth sensor. The recording is sped up six times.

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/result-omninav-dark.svg">
  <img src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/result-omninav-light.svg" alt="🎯 40 of 40 runs reached the goal">
</picture><br>
The obstacles were random every time and the robot never hit one.
</p>

`ROS 2` `Gazebo` `Python` `OpenCV`

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/divider-dark.svg">
  <img width="100%" src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/divider-light.svg" alt="">
</picture>
</p>

### 🦩 [bp-flamingo](https://github.com/Milmonk/bp-flamingo)

<a href="https://github.com/Milmonk/bp-flamingo">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/flamingo-dark.svg">
    <img align="right" width="380" src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/flamingo-light.svg" alt="Share of 1,000 captions in the requested language. German: 63.7% when written directly, 99.8% via English. French: 82.8% directly, 98.8% via English.">
  </picture>
</a>

**Image captions in German and French** · bachelor's thesis

OpenFlamingo describes photos from the Multi30K dataset. I compared two ways: asking for the caption directly in German or French, and writing it in English first and translating it with MarianMT. In the picture, every dot is one caption and red ones came out in the wrong language.

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/result-flamingo-dark.svg">
  <img src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/result-flamingo-light.svg" alt="🎯 Translation won on all 4 metrics">
</picture><br>
BLEU, chrF, METEOR and BERTScore.
</p>

`PyTorch` `Hugging Face` `SLURM` <br clear="both">

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/divider-dark.svg">
  <img width="100%" src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/divider-light.svg" alt="">
</picture>
</p>

### 🛬 skydesk

**Air traffic control for Košice Airport, with simulated traffic** · team of four · 🔒 private repository

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/skydesk-dark.svg">
  <img width="100%" src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/skydesk-light.svg" alt="Map of Košice Airport. An aircraft lands on runway 01 and taxies to its stand. Then the wind turns, snow starts and the next flight departs from runway 19.">
</picture>
</p>

A system for running the airport: flights, stands, taxi routes and weather. We built it for an artificial intelligence course.

👤 **My part:** the weather and how it changes operations, using the runway in both directions, the flight board and the deployment to Azure.

`React` `NestJS` `FastAPI` `PostgreSQL` `MySQL` `Docker` `Azure`

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/divider-dark.svg">
  <img width="100%" src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/divider-light.svg" alt="">
</picture>
</p>

### 📚 narrative-story-similarity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/narrative-dark.svg">
  <img align="left" width="380" src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/narrative-light.svg" alt="Votes of five language model judges on 400 test stories, two rows per judge, with every wrong answer marked in red. The majority vote is right for 311 of 400.">
</picture>

**Finding stories with a similar plot, not just a similar topic** · team of three · 🔒 private repository

Our solution to [SemEval-2026 Task 4](https://narrative-similarity-task.github.io). Five LLM judges pick which of two stories is closer to a reference. Each votes twice, in both orders, and the majority wins. Red is wrong.

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/result-narrative-dark.svg">
  <img src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/result-narrative-light.svg" alt="🎯 From 69.25% to 77.75% accuracy">
</picture><br>
The winner had 78.00%, but we ran ours after the competition.
</p>

`Python` `LLM` `NLP` <br clear="both">

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/divider-dark.svg">
  <img width="100%" src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/divider-light.svg" alt="">
</picture>
</p>

### 🚗 [autocena](https://github.com/Milmonk/autocena)

<a href="https://github.com/Milmonk/autocena">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/autocena-dark.svg">
    <img align="right" width="380" src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/autocena-light.svg" alt="A car park seen from above with 125 cars grouped by brand. Each car stands for 2,000 adverts in the data. Volkswagen has the most, followed by Mercedes-Benz, Audi, Opel and BMW.">
  </picture>
</a>

**What is a used car worth?** · team of two

A web app that estimates the market price of a car from 250,000 real adverts. Each car in the picture stands for 2,000 of them.

👤 **My part:** Azure deployment, CI/CD with GitHub Actions, the Gemini chat and email price alerts. The price model was trained by my teammate.

`React` `FastAPI` `PostgreSQL` `Azure` `GitHub Actions` `XGBoost` <br clear="both">

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/divider-dark.svg">
  <img width="100%" src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/divider-light.svg" alt="">
</picture>
</p>

### 💳 [paysim-fraud-detection](https://github.com/Milmonk/paysim-fraud-detection)

**Looking for fraud in 6.4 million simulated payments** · team of two

<p>
<a href="https://github.com/Milmonk/paysim-fraud-detection">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/paysim-dark.svg">
    <img width="100%" src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/paysim-light.svg" alt="All 4,258 frauds in the test period as circles, by time and amount. The decision tree found most of the large withdrawals, but transfers only in the first hours of each simulated day.">
  </picture>
</a>
</p>

Every circle is one fraud and its area is the amount. We compared three classifiers and always tested them on later payments than they were trained on. The selected decision tree catches large withdrawals, but transfers only in the first hours of each simulated day. So it finds few frauds, but the expensive ones:

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/result-paysim-dark.svg">
  <img src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/result-paysim-light.svg" alt="🎯 21% of the frauds, 51% of the money">
</picture>
</p>

`RapidMiner` `Python`

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/divider-dark.svg">
  <img width="100%" src="https://raw.githubusercontent.com/Milmonk/Milmonk/main/assets/divider-light.svg" alt="">
</picture>
</p>

<sub>The pictures are made from the projects' own data and recordings. The scripts are in [this repository](https://github.com/Milmonk/Milmonk/tree/main/scripts).</sub>
