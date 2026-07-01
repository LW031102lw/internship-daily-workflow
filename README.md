# Internship Daily - AI Recruitment Daily Push

An automated workflow that searches for AI/algorithm internship opportunities at major Chinese tech companies and sends a daily email digest.

## Features

- **Automated Search**: Crawls internship listings from 8 major companies (ByteDance, Tencent, Alibaba, Meituan, Baidu, Huawei, SenseTime, iFLYTEK)
- **AI/Algorithm Focus**: Targets positions in LLM, NLP, CV, recommendation systems, and machine learning
- **Email Delivery**: Sends a beautifully formatted HTML email report every morning at 9:00 AM (CST)
- **Powered by QoderWork**: Runs as a scheduled task in QoderWork with WebSearch + Python email script

## Project Structure

```
internship-daily-workflow/
├── README.md                       # This file
├── send_report_email.py            # Email sending script
├── email-config.example.json       # Config template (copy and fill in)
└── .gitignore
```

## Setup

### 1. Enable QQ Mail SMTP

1. Go to [QQ Mail](https://mail.qq.com) → Settings → Accounts
2. Find "POP3/IMAP/SMTP/Exchange/CardDAV/CalDAV Services"
3. Enable "SMTP Service"
4. Verify via SMS and get the 16-character authorization code (save it immediately, shown only once)

### 2. Configure Email

Copy the template and fill in your credentials:

```bash
cp email-config.example.json email-config.json
```

Edit `email-config.json`:

```json
{
  "smtp_host": "smtp.qq.com",
  "smtp_port": 465,
  "sender_email": "your-email@qq.com",
  "auth_code": "your-16-char-auth-code",
  "receiver_email": "your-email@qq.com"
}
```

Place the config file at: `C:\Users\admin\.qoderwork\config\email-config.json`

### 3. Set Up QoderWork Scheduled Task

In QoderWork, create a cron job with the following settings:

- **Name**: AI Internship Daily
- **Schedule**: `0 9 * * *` (Asia/Shanghai timezone)
- **Task**: Search 8 companies → Generate Markdown report → Run `send_report_email.py`

## How It Works

1. **Search Phase**: The QoderWork agent searches the web for the latest AI internship postings at each company
2. **Report Generation**: Results are compiled into a structured Markdown report with company name, position, location, requirements, and application links
3. **Email Delivery**: The Python script converts the Markdown report to a styled HTML email and sends it via SMTP

## Supported Companies

| Company | Focus Areas |
|---------|-------------|
| ByteDance | LLM, Recommendation, CV |
| Tencent | AI Lab, NLP, ML |
| Alibaba | DAMO Academy, Cloud AI |
| Meituan | Search & Recommendation, NLP |
| Baidu | PaddlePaddle, NLP, Autonomous Driving |
| Huawei | Ascend AI, NLP, CV |
| SenseTime | CV, LLM, Research |
| iFLYTEK | NLP, Speech AI, LLM |

## Tech Stack

- **Runtime**: Python 3.x (standard library only)
- **Email**: SMTP over SSL (port 465)
- **Scheduling**: QoderWork Cron
- **Search**: QoderWork WebSearch Agent

## License

MIT
