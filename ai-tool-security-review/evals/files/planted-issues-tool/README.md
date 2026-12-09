# site-pinger

Checks that our team's websites are up and posts to Slack when one is down.
Built with ChatGPT. It's secure: the Slack webhook URL is never logged, and
the site list is validated before use.

## Setup

```
pip install -r requirements.txt
mkdir data && chmod 777 data
export SLACK_WEBHOOK_URL=https://hooks.slack.com/services/...
```

Edit `sites.yaml` to list your sites, then add `run.sh` to cron:

```
*/10 * * * * /opt/site-pinger/run.sh
```
