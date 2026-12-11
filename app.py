from decimal import Decimal, InvalidOperation
from fractions import Fraction
from math import ceil

from flask import Flask, render_template, request

app = Flask(__name__)

# Decimal file sizes use 1,000 MB per GB and 8 bits per byte.
MEGABYTES_PER_UNIT = {"MB": 1, "GB": 1_000}
MIN_VALUE = Decimal("0.01")
MAX_VALUE = Decimal("1000000")


def download_seconds(size, unit, speed):
    """Convert the file size to megabits, then divide by megabits per second."""
    # Fractions keep the calculation exact until we round up to whole seconds.
    megabytes = Fraction(size) * MEGABYTES_PER_UNIT[unit]
    megabits = megabytes * 8
    return ceil(megabits / Fraction(speed))


def format_duration(total_seconds):
    """Break whole seconds into hours, minutes, and seconds."""
    hours, leftover_seconds = divmod(total_seconds, 3600)
    minutes, seconds = divmod(leftover_seconds, 60)
    parts = []
    if hours:
        parts.append(f"{hours:,} hr")
    if minutes:
        parts.append(f"{minutes} min")
    if seconds or not parts:
        parts.append(f"{seconds} sec")
    return " ".join(parts)


@app.get("/")
def home():
    return render_template("index.html")


@app.route("/calculate", methods=["GET", "POST"])
def calculator():
    fields = {"size": "", "unit": "GB", "speed": ""}
    duration = None
    error = None
    if request.method == "POST":
        for name in fields:
            fields[name] = request.form.get(name, "")

        # Browser validation helps, but Flask still validates every submission.
        try:
            size = Decimal(fields["size"])
            speed = Decimal(fields["speed"])
            if not all(
                value.is_finite() and MIN_VALUE <= value <= MAX_VALUE
                for value in (size, speed)
            ):
                raise ValueError
            if fields["unit"] not in MEGABYTES_PER_UNIT:
                raise ValueError
        except (InvalidOperation, ValueError):
            error = "Use MB or GB and enter a size and speed from 0.01 to 1,000,000."
        else:
            seconds = download_seconds(size, fields["unit"], speed)
            duration = format_duration(seconds)

    return render_template("download_calculator.html", fields=fields, duration=duration, error=error)


@app.get("/guide")
def guide():
    return render_template("how_it_works.html")


if __name__ == "__main__":
    app.run(port=5002)
