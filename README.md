# 🌾 Smart Agriculture Monitoring System

## 📌 Overview

This project is an IoT-based smart farming system that monitors temperature, humidity, and soil moisture in real-time using AWS Cloud.

---

## 🚀 Architecture

ESP32 (Wokwi) → AWS IoT Core → Lambda → DynamoDB → API Gateway → React Dashboard → SNS Alerts

---

## 🔧 Technologies Used

* ESP32 (Wokwi Simulation)
* AWS IoT Core
* AWS Lambda
* DynamoDB
* API Gateway
* React.js
* Chart.js
* SNS (Email Alerts)

---

## 📊 Features

* Real-time sensor monitoring
* Cloud-based data storage
* Interactive dashboard with graphs
* Email alerts for low soil moisture
* Auto-refresh dashboard

---

## ⚠️ Alert Condition

Alert is triggered when:
soil_moisture < 30

---

## ▶️ How to Run Dashboard

cd dashboard
npm install
npm start

---

## 📬 Output

* Live graphs for temperature, humidity, soil moisture
* Email alerts when soil moisture is low

---

VISHWA DATTA C