# Stochastic modelling and simulation of football match scores

Bachelor's thesis (Applied Data Science, Complutense University of Madrid) — David Martín Arranz.

## Overview

This project models and simulates the scoreline of Spanish First Division (La Liga) matches:

1. **Data** – historical match results from more than ten La Liga seasons (one CSV per season in `data/`).
2. **Descriptive analysis** – goals per season, home vs away distributions, mean/variance checks.
3. **Attack–defence Poisson regression** – a GLM `Goals ~ Home + Team + Opponent` that estimates each team's offensive and defensive strength and the home advantage.
4. **Goal intensities** – expected goals per match are converted into per-minute scoring rates for each team.
5. **Gillespie algorithm** – simulates how the score evolves minute by minute as a continuous-time stochastic process.
6. **Monte Carlo simulation** – 20,000 simulated matches to estimate win/draw/loss probabilities, the most likely final scores, comeback scenarios at minutes 45 and 60, and the Monte Carlo standard error.

The example in the notebook simulates **Betis (home) vs Real Madrid (away)**.

## Tech stack

Python · pandas · NumPy · statsmodels · SciPy · Matplotlib

## How to run

```bash
pip install -r requirements.txt
python download_data.py      # downloads seasons 2016-17 to 2025-26 into data/
jupyter notebook tfg_futbol.ipynb
```

## Data

Match results come from [football-data.co.uk](https://www.football-data.co.uk/spainm.php) (Spanish La Liga, `SP1`). The notebook only uses the columns `Date`, `HomeTeam`, `AwayTeam`, `FTHG` and `FTAG`. The 2025-26 season is in progress, so re-downloading it will include more matches than were used in the thesis.

---

**ES** – Trabajo Fin de Grado: modelización con regresión de Poisson ataque-defensa, simulación del marcador con el algoritmo de Gillespie y estimación de probabilidades mediante Monte Carlo con más de diez temporadas de La Liga.
