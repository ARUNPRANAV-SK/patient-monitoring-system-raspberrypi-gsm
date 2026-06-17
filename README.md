# Patient Monitoring System Using Raspberry Pi and GSM Module

[![Python - 3.11](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Raspberry Pi - 3 A+](https://img.shields.io/badge/Raspberry%20Pi-3%20A%2B-red?logo=raspberry-pi&logoColor=white)](https://www.raspberrypi.com/)
[![GSM Module - SIM900](https://img.shields.io/badge/GSM%20Module-SIM900-orange)](https://www.waveshare.com/wiki/SIM900_GSM/GPRS_Shield)
[![Interface - SPI / I2C / UART](https://img.shields.io/badge/Interface-SPI%20%2F%20I2C%20%2F%20UART-green)](#hardware-interconnection-matrix)
[![Field - Electronics & Communication Engineering](https://img.shields.io/badge/Field-Electronics%20%26%20Communication%2520Engineering-darkblue)](https://drngpit.ac.in/)

![Project Thumbnail](images/thumbnail.png)

An IoT-enabled, hardware-software integrated clinical patient monitoring system designed to continuously track vital human physiological signs—specifically body temperature and pulse/heart rate—in real time. In the event of abnormal health metric readings, the system leverages a GSM transceiver to dispatch automated emergency SMS alerts directly to medical caregivers, eliminating the strict requirement for constant internet connectivity.

---

## 📄 Abstract

Real-time monitoring of patients is critically important in modern healthcare because intervention must be timely and outcomes improved. In this project, we propose a low-cost, reliable patient monitoring system that is monitored with the help of a Raspberry Pi microcontroller and GSM module to monitor two vital parameters: heart rate and body temperature. Biomedical sensors collect data in real time which can then be processed by the Raspberry Pi. A pulse sensor measures heart rate while a digital temperature sensor measures body temperature. When the reading is abnormal, the system sends an SMS alert through the GSM module to the registered caregiver or medical personnel, making it possible to respond promptly without direct supervision.

Considering affordability and portability, this system is ideal for low-resource settings such as rural clinics, home-based care, and emergencies. Unlike the hospital-grade monitors of the past, it is compact, lightweight, and does not need internet connectivity, which makes it suitable for use outside the hospital. Its easy, user-friendly interface allows non-technical users, such as a family caregiver or community health worker, to operate the system. The modular design permits further expansion with other sensors or wireless capabilities, including Wi-Fi or Bluetooth. This project is a demonstration of the capabilities of embedded systems and mobile communication to provide accessible, real-time patient monitoring and enhance healthcare in underserved areas.

---

## ⚙️ System Architecture & Working Principle

The system architecture utilizes a **Raspberry Pi 3 Model A+** as the central processing unit (CPU). It interfaces with a **DHT11 digital temperature sensor** via a single-wire digital interface, and an analog **photoplethysmography (PPG) pulse sensor** via an **MCP3008 10-bit Analog-to-Digital Converter (ADC)** over the SPI serial bus. An **I2C-driven 16x2 Character LCD** continuously displays real-time health metrics.

If any vital parameter breaches the pre-configured medical safety thresholds:
1.  The Raspberry Pi registers the critical anomaly.
2.  It formats an alert message describing the specific emergency (e.g. low heart rate or critical body temperature).
3.  It dispatches AT serial command frames to the **GSM SIM900 Transceiver Module** over UART.
4.  The GSM module broadcasts an SMS message to pre-registered caregiver mobile phone numbers.

### 📌 System Block Diagram
![System Block Diagram](images/block_diagram.png)

*Figure 3.1: Hardware connection flow diagram representing interaction between sensors, Raspberry Pi central hub, LCD readout, and GSM network notification chain.*

---

## 🛠️ Hardware Requirements

| Component | Model | Purpose / Role | Hardware Interface |
| :--- | :--- | :--- | :--- |
| **SBC Controller** | Raspberry Pi 3 Model A+ | Central Processing Unit & Threshold Decision Logic | SPI, I2C, UART, GPIO |
| **ADC Controller** | MCP3008 | 8-Channel 10-Bit Analog-to-Digital Converter | SPI Serial Interface |
| **GSM Module** | SIM900 Module | Network cell communications & SMS transmission | UART Serial (`/dev/serial0`) |
| **Temperature Sensor** | DHT11 | Measures patient body temperature and room humidity | Digital GPIO Single-Wire |
| **Heart Rate Sensor** | Pulse Sensor Amped | PPG optical measurement of blood volume pulse | Analog input to MCP3008 CH0 |
| **Display Panel** | I2C LCD 16x2 Display | Visualizes vital signs locally for immediate inspection | I2C Bus (`0x27` address) |
| **Bus Bridge** | PCF8574 Interface | Converts parallel LCD pinout to 2-wire serial I2C | I2C Bus |

---

## 🔌 Hardware Interconnection Matrix

Below is the absolute pin mapping between the Raspberry Pi, sensors, ADC converter, I2C adapter, and the GSM shield.

### 1. Raspberry Pi 3 A+ to MCP3008 ADC (SPI Connection)
| Raspberry Pi Physical Pin | Pi GPIO Pin | MCP3008 Pin | Signal Function |
| :---: | :---: | :---: | :---: |
| Pin 1 | 3.3V Power | Pin 16 (VDD) | Digital Power Supply |
| Pin 17 | 3.3V Power | Pin 15 (VREF) | Analog Reference Voltage |
| Pin 9 | Ground | Pin 14 (AGND) | Analog Ground |
| Pin 25 | Ground | Pin 9 (DGND) | Digital Ground |
| Pin 23 | GPIO 11 | Pin 13 (CLK) | SPI Serial Clock |
| Pin 21 | GPIO 9 | Pin 12 (DOUT) | SPI Master In Slave Out (MISO) |
| Pin 19 | GPIO 10 | Pin 11 (DIN) | SPI Master Out Slave In (MOSI) |
| Pin 24 | GPIO 8 | Pin 10 (CS/SHDN) | SPI Chip Select (CE0) |

### 2. Sensor Connections
*   **Pulse Sensor (PPG)**:
    *   `VCC` ➡️ Raspberry Pi Pin 2 (5V Power)
    *   `GND` ➡️ Raspberry Pi Pin 6 (Ground)
    *   `Signal (Analog)` ➡️ MCP3008 Pin 1 (Analog Input Channel 0)
*   **DHT11 Temperature Sensor**:
    *   `VCC` ➡️ Raspberry Pi Pin 4 (5V Power)
    *   `GND` ➡️ Raspberry Pi Pin 14 (Ground)
    *   `Data (Digital)` ➡️ Raspberry Pi Pin 7 (GPIO 4)

### 3. Display Connections (I2C LCD 16x2)
*   `VCC` ➡️ Raspberry Pi Pin 2 (5V Power)
    *   `GND` ➡️ Raspberry Pi Pin 20 (Ground)
    *   `SDA` ➡️ Raspberry Pi Pin 3 (GPIO 2 - I2C SDA)
    *   `SCL` ➡️ Raspberry Pi Pin 5 (GPIO 3 - I2C SCL)

### 4. GSM Module SIM900 (UART Serial)
*   `VCC` ➡️ External 5V / 2.0A Dedicated Power Adapter *(Warning: Do not draw from RPi power rails)*
    *   `GND` ➡️ Raspberry Pi Pin 34 (Ground) & External PSU Ground *(Common ground required)*
    *   `RXD` ➡️ Raspberry Pi Pin 8 (GPIO 14 - UART TX)
    *   `TXD` ➡️ Raspberry Pi Pin 10 (GPIO 15 - UART RX)

---

## 📐 Circuit Schematic Diagram

![Circuit Schematic Diagram](images/circuit_diagram.jpg)

*Figure 3.2: Complete electrical routing diagram illustrating interconnections of sensors, power configurations, MCP3008 SPI lanes, and SIM900 UART tx/rx line.*

---

## 💾 Software Setup & Dependency Installations

### 1. Enabling Interface Buses on Raspberry Pi
Open the Raspberry Pi system terminal and configure the interface hardware blocks:
```bash
sudo raspi-config
```
Navigate to **Interfacing Options** and enable:
*   **SPI**: Required for communicating with the MCP3008 ADC converter.
*   **I2C**: Required for writing to the LCD screen.
*   **Serial Port**: Enable serial hardware port (`/dev/serial0`), and **disable** the console login shell over Serial.

Reboot the Raspberry Pi:
```bash
sudo reboot
```

### 2. Verify Devices on the I2C Bus
Ensure the LCD module is recognized by running:
```bash
i2cdetect -y 1
```
The screen adapter should present its hexadecimal slave address (typically at `0x27` or `0x3F`).

### 3. Install Package Dependencies
Install the required python libraries system-wide or inside your virtual environment:
```bash
sudo pip3 install Adafruit_DHT spidev pyserial RPLCD
```

---

## 🏃 Running the Monitor

1.  Clone the repository and enter the directory:
    ```bash
    git clone https://github.com/ARUNPRANAV-SK/patient-monitoring-system-raspberrypi-gsm.git
    cd patient-monitoring-system-raspberrypi-gsm
    ```
2.  Open [src/patient_monitor.py](src/patient_monitor.py) in a text editor.
3.  Modify the target mobile caregiver telephone number inside the `send_sms` function:
    ```python
    gsm_serial.write(b'AT+CMGS="+91XXXXXXXXXX"\r') # Replace X with real digits
    ```
4.  Execute the script with administrator privileges:
    ```bash
    sudo python3 src/patient_monitor.py
    ```

### 🚨 Configured Safety Thresholds
*   **Hypothermia Lower Limit**: `< 35.0 °C`
*   **Bradycardia Lower Limit**: `< 40 Beats Per Minute (BPM)`

When these bounds are crossed, the central loop invokes the AT Command sequence, instructing the SIM900 module to trigger cellular text alarms.

---

## 📊 Experimental Results & Evaluation

During simulation runs, the device was matched against clinical-grade comparative diagnostics. The sensory hardware demonstrated a temperature variance of less than `±1.0°C` and a heart rate variance within `±5 BPM`, making it highly suited for home care environments and low-resource remote installations where standard medical devices are unavailable.

### 📸 Hardware Prototype Assembly
![Hardware Prototype Setup](images/hardware_setup.jpg)

*Figure 6.1: Physical hardware prototype showing the Raspberry Pi, GSM shield, MCP3008 converter, I2C LCD, and connected biomedical sensory leads.*

---

## 👥 Student Project Team & Roles

*   **Arun Pranav SK** (Reg No. 710723106012) — *Lead System Architecture & Embedded Python Programming*
*   **Devaramya GM** (Reg No. 710723106022) — *Biomedical Sensor Calibrations & Interface Electronics*
*   **Dhivya KV** (Reg No. 710723106026) — *GSM Network Communications & SMS Alert Layer Design*
*   **Gobika N** (Reg No. 710723106030) — *LCD Display Drivers & Hardware Integration Testing*

### 🎓 Academic Supervision & Institution
*Department of Electronics and Communication Engineering, Dr. N.G.P. Institute of Technology, Coimbatore.*
*   **Mrs. S. Sasikala, M.E, (Ph.D)** — *Project Supervisor & Guide (Assistant Professor, Dept. of ECE)*
*   **Dr. P. Sampath, M.E, Ph.D.** — *Head of the Department (Professor, Dept. of ECE)*
*   **Dr. K. Sakthisudhan, M.E., Ph.D.** — *Mini-project Coordinator (Professor, Dept. of ECE)*

---

## 📚 References

1.  D. S. R. Krishnan, S. C. Gupta and T. Choudhury, *"An IoT based Patient Health Monitoring System,"* 2018 International Conference on Advances in Computing and Communication Engineering (ICACCE), Paris, France, 2018, pp. 01-07, doi: [10.1109/ICACCE.2018.8441708](https://doi.org/10.1109/ICACCE.2018.8441708).
2.  R. Rani, K. S. Gill, R. Chauhan and H. S. Pokhariyal, *"Holistic Health Tracking with Raspberry Pi: Innovations for a Healthier Future,"* 2024 Asian Conference on Intelligent Technologies (ACOIT), KOLAR, India, 2024, pp. 1-4, doi: [10.1109/ACOIT62457.2024.10941431](https://doi.org/10.1109/ACOIT62457.2024.10941431).
3.  C. K. Choubey, P. Thakur, I. Hussain, D. Deshalahre, L. Chavda and Isha, *"Performance Analysis of IoT-based Healthcare Monitoring System using Raspberry Pi,"* 2024 IEEE 9th International Conference for Convergence in Technology (I2CT), Pune, India, 2024, pp. 1-8, doi: [10.1109/I2CT61223.2024.10543391](https://doi.org/10.1109/I2CT61223.2024.10543391).
4.  M. S. Astriani, A. Kurniawan and N. N. Qomariyah, *"COVID-19 Self-Detection Magic Mirror With IoT-based Heart Rate and Temperature Sensors,"* 2021 2nd International Conference on Innovative and Creative Information Technology (ICITech), Salatiga, Indonesia, 2021, pp. 212-215, doi: [10.1109/ICITech50181.2021.9590150](https://doi.org/10.1109/ICITech50181.2021.9590150).
5.  V. Ravindran, R. Ponraj, C. Krishnakumar, S. Ragunathan, V. Ramkumar and K. Swaminathan, *"IoT-Based Smart Transformer Monitoring System with Raspberry Pi,"* 2021 Innovations in Power and Advanced Computing Technologies (i-PACT), Kuala Lumpur, Malaysia, 2021, pp. 1-7, doi: [10.1109/i-PACT52855.2021.9696779](https://doi.org/10.1109/i-PACT52855.2021.9696779).
