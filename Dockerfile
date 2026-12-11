FROM apache/spark:3.5.6

# Switch to root to install packages if necessary
USER root

# Install Great Expectations
RUN pip install --no-cache-dir great_expectations

# Switch back to the standard Spark user if required by your base image
# USER spark
