# 💊 MediTrack — Personal Medicine & Health Tracker

A CLI-based medicine and health tracking system built in Python.
Helps patients track their medicines, doses, symptoms and get health reports.

## The Problem It Solves
Every Indian household struggles with:
- Forgetting to take medicines on time
- Not knowing when medicines are about to expire
- Running out of stock without realising
- No record of what was taken and when

MediTrack solves all of this in one simple CLI app.

## Features
- Add and manage multiple patient profiles
- Add medicines with dosage, frequency, stock and expiry date
- Take doses — blocks expired and out of stock medicines automatically
- Log symptoms — no duplicate symptoms (uses set)
- View full patient report — medicines, symptoms, dose history
- View last 10 doses taken (deque)
- Check low stock across all patients
- Check medicines expiring within 30 days
- All data saved permanently to JSON

## Tech Stack
- Python 3
- OOP — 3 classes (Medicine, Patient, Tracker)
- Collections module — deque, Counter
- datetime — expiry checking, dose timestamps
- JSON — data persistence

## How to Run
```bash
python main.py
```

## Project Structure