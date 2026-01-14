#!/bin/bash

REMOTE_HOST=("root@node-app" "root@node-monitor")
LOCAL_HOST="root@node-ops"
# 1. 登录其他两台节点生成密钥对
for host in "${REMOTE_HOST[@]}"; do
        ssh $host "ssh-keygen -t rsa -f /root/.ssh/id_rsa -N ''"
done

# 2. 合并三台主机的公钥
cat /root/.ssh/id_rsa.pub > /tmp/ssh-keys
for host in "${REMOTE_HOST[@]}"; do
        ssh $host "cat /root/.ssh/id_rsa.pub" >> /tmp/ssh-keys
done

# 3. 将合并后的文件传到三台主机上
for host in "${REMOTE_HOST[@]}"; do
        scp /tmp/ssh-keys $host:/tmp/ssh-keys
        ssh $host "cat /tmp/ssh-keys >> /root/.ssh/authorized_keys && chmod 600 /root/.ssh/authorized_keys"
done
cat /tmp/ssh-keys >> /root/.ssh/authorized_keys
chmod 600 /root/.ssh/authorized_keys
