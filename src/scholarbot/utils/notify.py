from __future__ import annotations

import json
import os
import smtplib
import urllib.request
from dataclasses import dataclass
from email.message import EmailMessage
from typing import Optional


@dataclass
class NotificationConfig:
    webhook_url: Optional[str] = None
    email_enabled: bool = False
    smtp_host: Optional[str] = None
    smtp_port: int = 587
    smtp_user: Optional[str] = None
    smtp_password_env: Optional[str] = None
    email_from: Optional[str] = None
    email_to: Optional[str] = None


def send_webhook(webhook_url: str, payload: dict) -> None:
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        webhook_url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=10) as response:
        _ = response.read()


def send_email(config: NotificationConfig, subject: str, body: str) -> None:
    if not config.email_enabled:
        return
    if not (config.smtp_host and config.email_from and config.email_to):
        return
    password = None
    if config.smtp_password_env:
        password = os.environ.get(config.smtp_password_env)
    if not password:
        return
    msg = EmailMessage()
    msg["From"] = config.email_from
    msg["To"] = config.email_to
    msg["Subject"] = subject
    msg.set_content(body)
    with smtplib.SMTP(config.smtp_host, config.smtp_port) as server:
        server.starttls()
        if config.smtp_user:
            server.login(config.smtp_user, password)
        server.send_message(msg)
