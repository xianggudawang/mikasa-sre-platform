import logging
import time
import random
import sys
from datetime import datetime

# 配置日志基础设置
logging.basicConfig(
    level=logging.INFO, # 设置日志级别为 INFO
    # 这里的 format 必须与 Logstash 的 Grok 插件匹配
    format='%(asctime)s - %(levelname)s [%(threadName)s] %(name)s - %(message)s',
    handlers=[
        logging.FileHandler('/opt/logs/app/app.log'), # 将日志输出到指定文件
        logging.StreamHandler()                      # 同时将日志打印到终端屏幕
    ]
)

# 获取一个名为 'mikasa-app' 的日志记录器
logger = logging.getLogger('mikasa-app')

# 模拟业务基础数据
log_levels = ['INFO', 'WARNING', 'ERROR']
transactions = ['login', 'order', 'payment', 'query', 'logout']
users = ['user001', 'user002', 'user003', 'user004', 'user005']

def generate_log():
    """随机生成一条模拟业务日志"""
    level = random.choice(log_levels)       # 随机选择日志等级
    transaction = random.choice(transactions) # 随机选择业务动作
    user = random.choice(users)             # 随机选择用户
    duration = random.randint(10, 500)      # 随机生成 10-500 毫秒的耗时
    
    # 模拟 10% 的失败概率
    status = 'SUCCESS' if random.random() > 0.1 else 'FAILED'
    
    if level == 'INFO':
        # 记录正常的业务流程日志
        logger.info(f'{transaction} by {user} completed in {duration}ms, status: {status}')
    elif level == 'WARNING':
        # 记录业务响应缓慢的警告日志
        logger.warning(f'{transaction} by {user} took {duration}ms (slow)')
    else:
        # 模拟各种异常错误情况
        error_types = ['Timeout', 'DatabaseError', 'NetworkError', 'ValidationError']
        error = random.choice(error_types)
        logger.error(f'{transaction} failed for {user}: {error}, duration: {duration}ms')

if __name__ == '__main__':
    print("🚀 开始生成模拟业务日志... 按 Ctrl+C 停止运行")
    try:
        while True:
            generate_log() # 产生一条日志
            # 随机休眠一段时间，模拟真实的用户访问频率
            time.sleep(random.uniform(0.1, 1.0))
    except KeyboardInterrupt:
        # 捕获用户按 Ctrl+C 的操作，优雅停止
        print("\n🛑 收到停止指令，正在退出日志生成器...")
        sys.exit(0)
