#!/bin/bash
echo "------------开始故障模拟---------"
case  in
    "cpu")
        echo "注入CPU高压故障..."
        ssh root@node-app "dd if=/dev/zero of=/dev/null &"
        echo "CPU负载已提高，检查监控告警..."
        ;;
    "memory")
        echo "注入内存泄漏故障..."
        ssh root@node-app "python3 -c 'a = []
while True:
    a.append(\"x\" * 1024 * 1024)' &"
        echo "内存使用已增加，检查监控..."
        ;;
    "network")
        echo "注入网络延迟故障..."
        ssh root@node-app "tc qdisc add dev eth0 root netem delay 100ms"
        echo "网络延迟已增加100ms..."
        ;;
    "service")
        echo "停止应用服务..."
        ssh root@node-app "docker stop demo-app"
        echo "服务已停止，检查健康检查..."
        ;;
    "disk")
        echo "填充磁盘空间..."
        ssh root@node-app "dd if=/dev/zero of=/tmp/testfile bs=1M count=5000"
        echo "磁盘空间已占用5GB..."
        ;;
    "clean")
        echo "清理所有故障..."
        ssh root@node-app "pkill -f 'dd if=/dev/zero'"
        ssh root@node-app "pkill -f python3"
        ssh root@node-app "tc qdisc del dev eth0 root"
        ssh root@node-app "docker start demo-app 2>/dev/null || true"
        ssh root@node-app "rm -f /tmp/testfile"
        echo "所有故障已清理"
        ;;
    *)
        echo "用法: -bash {cpu|memory|network|service|disk|clean}"
        ;;
esac

