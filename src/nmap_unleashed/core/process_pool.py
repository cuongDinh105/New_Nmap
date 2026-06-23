import subprocess  # nosec
from datetime import datetime
from typing import List, Dict, Any
from nmap_unleashed.core.scan_job import ScanJob
from nmap_unleashed.core.models import ScanJobStatus
from nmap_unleashed.logging_system.logger import setup_worker_logger


class ProcessPool:
    def __init__(self, max_workers: int = 4, log_queue: Any = None):
        self.max_workers = max_workers
        self.running_jobs: Dict[str, tuple[ScanJob, subprocess.Popen[str]]] = {}
        self.completed_jobs: List[ScanJob] = []
        self.logger = setup_worker_logger(log_queue) if log_queue else None

    def execute_job(self, job: ScanJob) -> None:
        """Starts a scan job in a new process."""
        cmd = ["nmap"] + job.arguments + [job.target]
        if self.logger:
            self.logger.debug(f"Executing: {' '.join(cmd)}")

        job.start_time = datetime.now()
        job.status = ScanJobStatus.RUNNING

        try:
            process = subprocess.Popen(  # nosec B603
                cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
            )
            job.pid = process.pid
            self.running_jobs[job.job_id] = (job, process)
        except FileNotFoundError:
            job.status = ScanJobStatus.FAILED
            job.failure_reason = "Nmap executable not found. Please install nmap."
            job.stderr = job.failure_reason
            job.end_time = datetime.now()
            job.duration = (job.end_time - job.start_time).total_seconds()
            self.completed_jobs.append(job)
            if self.logger:
                self.logger.error(f"Job {job.job_id} failed: Nmap not found.")
        except Exception as e:
            job.status = ScanJobStatus.FAILED
            job.failure_reason = str(e)
            job.stderr = str(e)
            job.end_time = datetime.now()
            job.duration = (job.end_time - job.start_time).total_seconds()
            self.completed_jobs.append(job)
            if self.logger:
                self.logger.error(f"Job {job.job_id} failed: {e}")

    def poll(self) -> None:
        """Checks for finished processes."""
        finished_ids = []
        for job_id, (job, process) in self.running_jobs.items():
            if process.poll() is not None:
                # Use communicate only when process is already finished to be safe
                stdout, stderr = process.communicate()
                job.stdout = stdout
                job.stderr = stderr
                job.return_code = process.returncode
                job.end_time = datetime.now()
                if job.start_time:
                    job.duration = (job.end_time - job.start_time).total_seconds()

                if job.return_code == 0:
                    job.status = ScanJobStatus.COMPLETED
                else:
                    job.status = ScanJobStatus.FAILED
                    job.failure_reason = f"Nmap exited with code {job.return_code}"

                self.completed_jobs.append(job)
                finished_ids.append(job_id)
                if self.logger:
                    self.logger.info(
                        f"Job {job.job_id} for {job.target} finished with status {job.status.value}"
                    )

        for job_id in finished_ids:
            del self.running_jobs[job_id]

    def terminate_all(self) -> None:
        """Terminates all running processes."""
        for job_id, (job, process) in self.running_jobs.items():
            try:
                process.terminate()
                # Wait up to 2 seconds for process to exit
                try:
                    process.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()

                job.status = ScanJobStatus.CANCELLED
                job.failure_reason = "Terminated by user."
                job.end_time = datetime.now()
                if job.start_time:
                    job.duration = (job.end_time - job.start_time).total_seconds()
                self.completed_jobs.append(job)
            except Exception as e:
                if self.logger:
                    self.logger.error(f"Error terminating job {job_id}: {e}")

        self.running_jobs.clear()
