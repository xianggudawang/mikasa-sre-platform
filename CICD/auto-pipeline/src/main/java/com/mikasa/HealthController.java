package com.mikasa;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
// 导入 Actuator 健康相关的类
import org.springframework.boot.actuate.health.Health;
import org.springframework.boot.actuate.health.HealthIndicator;
import org.springframework.stereotype.Component;

// 核心 REST 控制器
@RestController
public class HealthController {
	
	/**
	 * 简单的健康检查端点，通常用于负载均衡器的 Liveness 检查 (存活探针)。
	 * 访问路径：/health
	 */
	@GetMapping("/health")
	public String health() {
		return "OK";
	}
	
	/**
	 * 指标提示端点，提示用户真正的 Prometheus 指标在 /actuator/prometheus
	 * 访问路径：/metrics
	 */
	@GetMapping("/metrics")
	public String metrics() {
		return "Metrics endpoint - use /actuator/prometheus";
	}
}

// 自定义 Actuator 健康指示器，用于丰富 /actuator/health 报告
@Component
class CustomHealthIndicator implements HealthIndicator {
	
	@Override
	public Health health() {
		// 运行自定义检查逻辑
		boolean running = checkSystem();
		
		if (running) {
			// 返回 UP 状态，并附加自定义详情
			return Health.up().withDetail("service", "running").build();
		} else {
			// 返回 DOWN 状态，并附加自定义详情
			return Health.down().withDetail("service", "stopped").build();
		}
	}
	
	/**
	 * 实际检查业务逻辑，例如检查数据库连接、外部服务状态等
	 */
	private boolean checkSystem() {
		// 实际应用
		return true;
	}
}
