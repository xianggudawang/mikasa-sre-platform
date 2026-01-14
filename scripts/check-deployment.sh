#!/bin/bash
echo "------------开始验证-------------"
#节点IP信息
NODE_APP=node-app
NODE_OPS=node-ops
NODE_MONITOR=node-monitor

check_service(){
	local service_name=$1
	local service_url=$2
	local service_expect=$3
	if curl -sL "$service_url" | grep -q "$service";then
		echo "$service_name 服务正常"
	else
		echo "$service_name 服务异常请检查"
	fi
}

echo "1.检查基础服务($NODE_APP)"
check_service nginx-exporter http://$NODE_APP:9113 "NGINX"
check_service node-exporter http://$NODE_APP:9100 "Node" 
check_service nginx-service http://$NODE_APP:80/health "OK"
check_service app-service http://$NODE_APP:8080/actuator/prometheus "system"

echo "2.检查监控服务"
check_service prometheus http://$NODE_MONITOR:9090 "query"
check_service grafana http://$NODE_MONITOR:3000 "login"

echo "3.检查日志服务" 
check_service Elasticsearch http://$NODE_MONITOR:9200 "Search"
check_service kibana http://$NODE_MONITOR:5601 "kibana"

echo "4.检查CI/CD服务"
check_service GitLab http://$NODE_OPS:80 "GitLab"
check_service Jenkins http://$NODE_OPS:8080 "jenkins"

echo "---------------验证结束------------"
