import logging
import random
import sys
import time
from datetime import datetime

logging.basicConfig(
    # nginx日志格式（简化）
    format='%(message)s',
    # nginx日志时间
    datefmt='%d/%b/%Y:%H:%M:%S %z',
    handlers=[
        logging.FileHandler('/opt/logs/nginx/access.log'),
        logging.StreamHandler()
    ],
    level=logging.INFO)
logger = logging.getLogger("nginx")

# 日志列表
remote_addrs = ["127.0.0.1","10.20.17.90","8.8.8.8","6.6.6.6"]
requests = ["GET / HTTP/1.1", "POST /api HTTP/1.1", "PUT /api HTTP/1.1"]
re_status = ["200", "301","404","502"]
body_bytes_sents = random.randint(1,1000)
http_user_agents = ["curl","windows","macos"]

def create_nginx_log():
    remote_addr = random.choice(remote_addrs)
    time_local = datetime.now().strftime("%d/%b/%Y %H:%M:%S %z")
    request = random.choice(requests)
    status = random.choice(re_status)
    body_bytes_sent = body_bytes_sents
    http_user_agent = random.choice(http_user_agents)
    logger.info(f'{remote_addr} - - [{time_local}] "{request}" "{status} {body_bytes_sent}" "{http_user_agent}" "-"')

if __name__ == "__main__":
    # 循环生成日志，通过ctrl+c来退出
    print("开始生成nginx日志.... 如需退出请按键ctrl+c")
    try:
        while True:
            create_nginx_log()
            # 休眠一段时间，模拟随机时间日志生成
            time.sleep(random.uniform(0.1,1.0))
    except KeyboardInterrupt:
        print("/n退出生成日志脚本中....")
        sys.exit(0)


