FROM openjdk:8u342-jre-slim  
LABEL maintainer="mikasa"
ARG JAR_FILE=target/*.jar
COPY ${JAR_FILE} app.jar
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "/app.jar"]
