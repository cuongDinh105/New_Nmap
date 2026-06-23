import uuid
import time
from datetime import datetime
from typing import List, Dict, Any
from nmap_unleashed.core.scan_job import ScanJob
from nmap_unleashed.core.models import ScanJobStatus
from nmap_unleashed.core.process_pool import ProcessPool
from nmap_unleashed.logging_system.models import LogEntry, EventType
from nmap_unleashed.logging_system.logger import setup_worker_logger

class Scanner:
    def __init__(self, threads: int = 4, log_queue: Any = None):
        self.pool = ProcessPool(max_workers=threads, log_queue=log_queue)
        self.queued_jobs: List[ScanJob] = []
        self.all_jobs: Dict[str, ScanJob] = {}
        self.logger = setup_worker_logger(log_queue) if log_queue else None
        self.correlation_id = str(uuid.uuid4())

    def enqueue(self, target: str, arguments: List[str]) -> str:
        """Adds a new target to the scan queue."""
        job_id = str(uuid.uuid4())
        job = ScanJob(job_id=job_id, target=target, arguments=arguments)
        self.queued_jobs.append(job)
        self.all_jobs[job_id] = job
        if self.logger:
            self.logger.info(LogEntry(
                timestamp=datetime.now(),
                level="INFO",
                component="scanner",
                event=EventType.SCAN_STARTED,
                message=f"Enqueued job {job_id} for {target}",
                correlation_id=self.correlation_id,
                metadata={"target": target, "job_id": job_id}
            ))
        return job_id

    def start(self) -> None:
        """Main loop to process the queue. (Usually run in a thread or handled by a dashboard)"""
        while self.queued_jobs or self.pool.running_jobs:
            # 1. Fill the pool
            while (
                len(self.pool.running_jobs) < self.pool.max_workers and self.queued_jobs
            ):
                job = self.queued_jobs.pop(0)
                self.pool.execute_job(job)

            # 2. Check for finished jobs
            self.pool.poll()

            # 3. Small sleep to avoid CPU spinning if empty
            if self.pool.running_jobs:
                time.sleep(0.1)

    def stop(self) -> None:
        """Stops all running and clears queued jobs."""
        self.queued_jobs.clear()
        self.pool.terminate_all()
        if self.logger:
            self.logger.warning("Scanner stopped.")

    def get_running_jobs(self) -> List[ScanJob]:
        return [job for job, proc in self.pool.running_jobs.values()]

    def get_completed_jobs(self) -> List[ScanJob]:
        return [
            job
            for job in self.pool.completed_jobs
            if job.status == ScanJobStatus.COMPLETED
        ]

    def get_failed_jobs(self) -> List[ScanJob]:
        return [
            job
            for job in self.pool.completed_jobs
            if job.status == ScanJobStatus.FAILED
        ]

    def get_cancelled_jobs(self) -> List[ScanJob]:
        return [
            job
            for job in self.pool.completed_jobs
            if job.status == ScanJobStatus.CANCELLED
        ]

    def get_queued_jobs(self) -> List[ScanJob]:
        return self.queued_jobs
