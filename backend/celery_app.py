from celery import Celery

celery = Celery(
  "tasks",
  broker="redis://localhost:6379/0",
  backend="redis://localhost:6379/0"
)

celery.conf.timezone = "Asia/Kolkata"

celery.conf.beat_schedule = {
  "daily-booking-report": {
      "task": "tasks.send_daily_booking_status",
      "schedule": 86400.0,   # once every day
  }
}