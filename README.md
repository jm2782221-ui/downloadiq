# DownloadIQ

A Flask and Bootstrap 5 app for the CIS 2020 Python capstone. It estimates how long a file download will take from the file size and connection speed.

## Live site

[Open DownloadIQ on Render](https://downloadiq-cis2020.onrender.com)

## Run locally

Open a terminal in the `DownloadIQ` project folder. Install Python 3.10 or later if needed.

```bash
python -m venv .venv
```

Activate the environment with `source .venv/bin/activate` on macOS or Linux. In Windows PowerShell, use `.venv\Scripts\Activate.ps1`.

```bash
python -m pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:5002](http://127.0.0.1:5002) in your browser. Use Ctrl+C in the terminal to stop Flask.

## Pages and files

| URL | Template | Purpose |
| --- | --- | --- |
| `/` | `templates/index.html` | Home page and worked example |
| `/calculate` | `templates/download_calculator.html` | Interactive form and Python result |
| `/guide` | `templates/how_it_works.html` | Instructions and explanation |

The pages share `templates/base.html` for navigation and the footer. Bootstrap and the custom stylesheet are served from `static/`.

## What this project demonstrates

- Flask reads and validates the submitted file size, unit, and speed. `Decimal` reads decimal inputs such as 4.5 exactly.
- Python converts the size to MB using 1 GB = 1,000 MB, multiplies by 8 to get megabits, and divides by the speed in Mbps. `Fraction` keeps the arithmetic exact until `ceil()` rounds up to a whole second.
- `divmod()` breaks the result into hours, minutes, and seconds for the template.

## Try it

Enter **4.5 GB** at **100 Mbps** for an estimated **6 min**. Estimates assume a steady connection.

For the rounding example, enter **2.1 MB** at **0.3 Mbps**. That is 16.8 megabits divided by 0.3 Mbps, which gives exactly **56 seconds**.

## Personal testing

I successfully tested DownloadIQ on my own PC.

## What I learned

This project helped me understand how Python handles decimal numbers and why rounding errors can affect calculations.

## AI assistance

Excerpts from my prompts

> Build three separate beginner-friendly Flask web applications for my CIS 2020 Python capstone.
>
> Review and explain the download-time calculation.
>
> Fix floating-point rounding errors using a reliable, beginner-friendly approach.
>
> Verify that 2.1 MB at 0.3 Mbps returns exactly 56 seconds.

AI generated the initial Flask structure and helped revise the calculation to use exact fractions before rounding.
