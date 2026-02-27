# 📞 Call Recording Automation System

A lightweight internal web application built with Django that allows teams to search, play, and download call recordings directly from network storage.

## 🚀 Problem

Call recordings existed on the network, but users had to manually request recordings from the IT/Network team, causing delays and repetitive work.

## ✅ Solution

This system automates the process by providing a self-service interface.

Users can:

* Enter phone number
* Select date
* Instantly fetch recordings
* Play recordings in browser
* Download recordings

  
![Single Page Application](https://raw.githubusercontent.com/vikashbaria/Internal-call-recording-fetcher-portal-same-network/refs/heads/main/Single_Page_Application.png)

## 🧠 Key Features

* Dynamic network folder detection (RECYYYYMM/YYYYMMDD)
* Phone-based recording filtering
* Inline audio playback
* Download support
* Session-based file handling
* Single-page workflow
* Internal network deployment

## 🏗 Tech Stack

* Python
* Django
* Bootstrap
* Network Shared Storage (SMB)

## 📂 Folder Structure Logic

Network recordings follow:

\\SERVER\RECYYYYMM\YYYYMMDD\recording.wav

Example:

\\10.0.0.00\REC202602\20260202\file.wav

The system builds paths dynamically based on selected date.

## 🔐 Usage

This tool is intended for **internal use only**.

## 💡 Impact

* Reduced dependency on IT for recordings
* Faster turnaround time
* Process automation
* Self-service access for teams

## 👨‍💻 Author

Built as part of internal automation initiatives to improve operational efficiency.
