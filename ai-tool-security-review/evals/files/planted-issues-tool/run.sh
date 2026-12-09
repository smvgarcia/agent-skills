#!/bin/bash
# Cron entry point. Always runs the latest version.
cd /opt/site-pinger
git pull
pip install -U -r requirements.txt
python3 pinger.py
