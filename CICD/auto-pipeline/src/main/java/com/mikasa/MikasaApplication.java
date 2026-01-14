package com.mikasa;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication // 关键注解：标识这是 Spring Boot 启动类
public class MikasaApplication {

    public static void main(String[] args) {
        SpringApplication.run(MikasaApplication.class, args);
    }
}
