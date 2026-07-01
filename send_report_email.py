"""
Send internship daily report via email.
Usage: python send_report_email.py <report_file_path>
"""
import json
import smtplib
import sys
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.header import Header
from datetime import datetime

CONFIG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "email-config.json")

def load_config():
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def read_report(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def markdown_to_simple_html(md_text):
    """Simple markdown to HTML conversion for email rendering."""
    import re
    lines = md_text.split("\n")
    html_lines = []
    in_list = False

    for line in lines:
        stripped = line.strip()

        # Headers
        if stripped.startswith("### "):
            if in_list:
                html_lines.append("</ul>")
                in_list = False
            html_lines.append(f"<h3 style='color:#1a73e8;margin:16px 0 8px 0;'>{stripped[4:]}</h3>")
        elif stripped.startswith("## "):
            if in_list:
                html_lines.append("</ul>")
                in_list = False
            html_lines.append(f"<h2 style='color:#0d47a1;border-bottom:2px solid #1a73e8;padding-bottom:4px;margin:20px 0 10px 0;'>{stripped[3:]}</h2>")
        elif stripped.startswith("# "):
            if in_list:
                html_lines.append("</ul>")
                in_list = False
            html_lines.append(f"<h1 style='color:#0d47a1;margin:24px 0 12px 0;'>{stripped[2:]}</h1>")
        # Bullet list items
        elif stripped.startswith("- ") or stripped.startswith("* "):
            if not in_list:
                html_lines.append("<ul style='margin:4px 0;padding-left:20px;'>")
                in_list = True
            item_text = stripped[2:]
            item_text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', item_text)
            item_text = re.sub(r'\[(.+?)\]\((.+?)\)', r'<a href="\2" style="color:#1a73e8;">\1</a>', item_text)
            html_lines.append(f"<li style='margin:4px 0;line-height:1.6;'>{item_text}</li>")
        # Empty line
        elif stripped == "":
            if in_list:
                html_lines.append("</ul>")
                in_list = False
            html_lines.append("<br/>")
        # Regular paragraph
        else:
            if in_list:
                html_lines.append("</ul>")
                in_list = False
            text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', stripped)
            text = re.sub(r'\[(.+?)\]\((.+?)\)', r'<a href="\2" style="color:#1a73e8;">\1</a>', text)
            html_lines.append(f"<p style='margin:6px 0;line-height:1.6;'>{text}</p>")

    if in_list:
        html_lines.append("</ul>")

    return "\n".join(html_lines)

def send_email(config, subject, html_body):
    msg = MIMEMultipart("alternative")
    msg["From"] = config["sender_email"]
    msg["To"] = config["receiver_email"]
    msg["Subject"] = Header(subject, "utf-8")

    html_part = MIMEText(html_body, "html", "utf-8")
    msg.attach(html_part)

    with smtplib.SMTP_SSL(config["smtp_host"], config["smtp_port"]) as server:
        server.login(config["sender_email"], config["auth_code"])
        server.sendmail(config["sender_email"], config["receiver_email"], msg.as_string())

    print(f"Email sent to {config['receiver_email']}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python send_report_email.py <report_file_path>")
        sys.exit(1)

    report_path = sys.argv[1]
    if not os.path.exists(report_path):
        print(f"Report file not found: {report_path}")
        sys.exit(1)

    config = load_config()
    if config["sender_email"] == "YOUR_EMAIL@qq.com":
        print("ERROR: Please edit email-config.json with your real QQ email and auth code.")
        sys.exit(1)

    report_md = read_report(report_path)
    today = datetime.now().strftime("%Y-%m-%d")
    subject = f"AI Internship Daily - {today}"

    html_body = f"""
    <div style="font-family: 'Microsoft YaHei', 'PingFang SC', sans-serif; max-width: 680px; margin: 0 auto; padding: 20px; color: #333;">
        <div style="background: linear-gradient(135deg, #1a73e8, #0d47a1); padding: 20px; border-radius: 8px 8px 0 0; color: white; text-align: center;">
            <h1 style="margin:0; font-size: 22px;">AI Internship Daily</h1>
            <p style="margin: 6px 0 0 0; opacity: 0.9;">{today}</p>
        </div>
        <div style="padding: 20px; border: 1px solid #e0e0e0; border-top: none; border-radius: 0 0 8px 8px; background: #fafafa;">
            {markdown_to_simple_html(report_md)}
        </div>
        <p style="text-align: center; color: #999; font-size: 12px; margin-top: 16px;">
            Powered by QoderWork | Good luck with your internship search!
        </p>
    </div>
    """

    send_email(config, subject, html_body)

if __name__ == "__main__":
    main()
