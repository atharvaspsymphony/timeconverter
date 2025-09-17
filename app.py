import streamlit as st
import datetime
import pytz
from dateutil.relativedelta import relativedelta

# NSE epoch start
nse_epoch = datetime.datetime(1980, 1, 1, 0, 0, 0)

st.title("NSE Epoch Time Converter")

# Input field for ls (epoch seconds since 1980-01-01)
ls = st.number_input("Enter (epoch seconds since 1980-01-01)", value=1443105000, step=1)

if ls:
    # Convert to UTC (GMT)
    utc_time = nse_epoch + datetime.timedelta(seconds=ls)
    utc_time = utc_time.replace(tzinfo=pytz.UTC)

    # Convert to local timezone (system tz)
    local_time = utc_time.astimezone()

    # Relative time difference
    now = datetime.datetime.now(datetime.timezone.utc)
    diff = relativedelta(now, utc_time)
    relative_str = f"{diff.years} years, {diff.months} months, {diff.days} days ago"

    st.write(f"**GMT:** {utc_time.strftime('%A, %B %d, %Y %I:%M:%S %p')} UTC")
    st.write(f"**Your time zone:** {local_time.strftime('%A, %B %d, %Y %I:%M:%S %p %Z%z')}")
    st.write(f"**Relative:** {relative_str}")
