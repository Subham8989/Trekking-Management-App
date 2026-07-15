from celery_app import celery
from flask_mail import Message

from .api import create_app
from .api.extensions import db, mail
from .api.models import User, Trek

app = create_app()


@celery.task(name="tasks.send_daily_booking_status")
def send_daily_booking_status():

  with app.app_context():

    users = User.query.all()

    for user in users:
      bookings = user.treks
      if len(bookings) == 0:
        continue

      body = f"""
Hello {user.name},

Here is your booking status.

"""
      for trek in bookings:

        body += f"""
--------------------------------
Trek : {trek.name}
Location : {trek.location}
Status : {trek.status.value}
Duration : {trek.duration} Days
--------------------------------

"""

      body += "\nThank you for choosing SkyRidge."

      msg = Message(
          subject="Daily Trek Booking Status",
          recipients=[user.email],
          body=body
      )

      mail.send(msg)