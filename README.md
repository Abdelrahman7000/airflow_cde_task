Overview
========

In this project we build a simple ETL pipeline using python, Airflow, and postgres to download some
wikipedia data that are related to the number of wikipedia page views for different companies, then we load this data into a database for further analysis, and this process is orchestracted using Airflow.

How to Run
================
1. Install [Astro CLI](https://www.astronomer.io/docs/astro/cli/install-cli)
2. Clone this repo
3. Run:

```bash
./start.sh
```
4. Open Airflow UI at http://localhost:8080

Findings
================
<img src='https://github.com/user-attachments/assets/ce216d17-618b-44f8-aed6-c9360de6f78c'>

As we see, Google has the highest number of page views at 00:00 on October 1, 2025.
