from apscheduler.schedulers.background import BackgroundScheduler
from app.services.ops_service import run_operations_agent
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def scheduled_job():
    logger.info("Running scheduled operations agent...")
    result = run_operations_agent()
    logger.info("Scheduled job completed. Alerts: %s", result["alerts"])

scheduler = BackgroundScheduler()
# Schedule to run every day at 9 AM
scheduler.add_job(scheduled_job, 'cron', hour=9, minute=0)
scheduler.start()
logger.info("Scheduler started.")
