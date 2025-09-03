import psutil
import schedule
import time
import datetime
import os

file_log = "SystemHealth.log"
def sys_health_log(cpu,memory,disk):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(file_log,"a") as log:
        log.write(f"[{timestamp}] | CPU: {cpu:.1f}% | Memory: {memory:.1f}% | Disk: {disk:.1f}%\n")

def sys_health_check():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    # print(f'CPU: {cpu}% | Memory: {memory}% | Disk: {disk}%')
    sys_health_log(cpu,memory,disk)



schedule.every(5).seconds.do(sys_health_check)

while True:
    schedule.run_pending()
    time.sleep(1)


