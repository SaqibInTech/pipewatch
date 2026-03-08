"""Notification dispatchers for Pipewatch drift alerts."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pipewatch.config import NotificationChannel
    from pipewatch.storage.models import DriftEvent


async def dispatch_notifications(
    channels: list[NotificationChannel],
    events: list[DriftEvent],
) -> None:
    """Dispatch drift events to all configured notification channels."""
    for channel in channels:
        try:
            if channel.type == "slack":
                from pipewatch.notify.slack import send_slack_notification

                await send_slack_notification(channel.webhook, events)
            elif channel.type == "discord":
                from pipewatch.notify.discord import send_discord_notification

                await send_discord_notification(channel.webhook, events)
            elif channel.type == "webhook":
                from pipewatch.notify.webhook import send_webhook_notification

                await send_webhook_notification(channel.webhook, events)
        except Exception:
            import structlog

            structlog.get_logger().warning("notification_failed", channel_type=channel.type)
