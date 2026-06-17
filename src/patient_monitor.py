#!/usr/bin/env python3
"""
Patient Monitoring System Using Raspberry Pi and GSM Module
Author: Arun Pranav SK
Degree: B.E Electronics and Communication Engineering
Institution: Dr. N.G.P Institute of Technology

This script runs on a Raspberry Pi central unit. It continuously monitors:
1. Body Temperature (using DHT11 temperature sensor on digital GPIO).
2. Heart Rate/Pulse (using an analog pulse sensor converted via MCP3008 ADC on SPI interface).

Vital parameters are displayed on an I2C 16x2 LCD screen. Whenever vital readings breach
critical thresholds, the GSM SIM900 module sends emergency SMS alerts to medical caregivers.
"""

import time 
import Adafruit_DHT 
import spidev 
import serial 
from RPLCD.i2c import CharLCD 
 
# ==========================================
# === Initialize Hardware Configurations ===
# ==========================================
 
# 1. DHT11 temperature sensor on digital GPIO pin 4
DHT_SENSOR = Adafruit_DHT.DHT11 
DHT_PIN = 4 
 
# 2. MCP3008 Analog-to-Digital Converter via SPI bus 0
spi = spidev.SpiDev() 
spi.open(0, 0)  # SPI bus 0, Chip Select (CS) 0 
spi.max_speed_hz = 1350000 
 
# 3. I2C 16x2 LCD Display (PCF8574 backpack, default address 0x27)
# Note: verify address using command 'i2cdetect -y 1'
lcd = CharLCD('PCF8574', 0x27) 
 
# 4. GSM SIM900 Module on UART serial interface (/dev/serial0)
# Default UART hardware serial configuration: 9600 baud rate, 8-N-1
gsm_serial = serial.Serial("/dev/serial0", baudrate=9600, timeout=1) 
 
# ==========================================
# === Critical Threshold Configurations ===
# ==========================================
TEMP_THRESHOLD = 35.0  # Celsius (Lower limit representing hypothermia risk) 
PULSE_THRESHOLD = 40   # Beats Per Minute (BPM) (Lower limit representing bradycardia risk) 
 
# ==========================================
# === Sensor Helper Functions ============
# ==========================================

def read_adc(channel): 
    """
    Reads a 10-bit digital value from the specified MCP3008 channel (0 to 7).
    Standard SPI frame for MCP3008: [Start Bit, SGL/DIFF, Don't Care]
    """
    if channel < 0 or channel > 7:
        return 0
    adc = spi.xfer2([1, (8 + channel) << 4, 0]) 
    data = ((adc[1] & 3) << 8) + adc[2] 
    return data 

def send_sms(message): 
    """
    Instructs the GSM Module SIM900 to send an SMS alert.
    Uses AT Commands:
    - AT+CMGF=1: Set message format to Text Mode
    - AT+CMGS="+1234567890": Initiate SMS transfer to phone number
    - Ctrl+Z (ASCII 26): Trigger sending action
    """
    print(f"GSM SIM900: Preparing to send SMS alert: '{message}'...")
    gsm_serial.write(b'AT+CMGF=1\r')  # Enable text format
    time.sleep(1) 
    
    # Replace the placeholder number below with the caregiver's target cell number
    gsm_serial.write(b'AT+CMGS="+919876543210"\r')  
    time.sleep(1) 
    
    gsm_serial.write(message.encode() + b"\r") 
    time.sleep(1) 
    
    # Ctrl+Z code (ASCII value 26) signals the GSM transceivers to transmit
    gsm_serial.write(bytes([26]))  
    time.sleep(3) 
    print("GSM SIM900: SMS transmission complete.")

# ==========================================
# === Central Processing Loop =============
# ==========================================

print("System Initialized. Continuous patient monitoring loop active...")
lcd.clear()
lcd.write_string("PMS Initializing...")
time.sleep(2)

try:
    while True: 
        # Read temperature from DHT11
        humidity, temperature = Adafruit_DHT.read(DHT_SENSOR, DHT_PIN) 
        
        # Read raw pulse sensor value from Channel 0 of MCP3008 ADC
        pulse_raw_val = read_adc(0)  
        # Convert raw analog signals (0-1023) to estimated beats per minute (BPM)
        pulse = int((pulse_raw_val / 1023.0) * 100)  
     
        # Update LCD screen readings
        lcd.clear() 
        if temperature is not None: 
            lcd.write_string(f"Temp: {temperature:.1f} C") 
        else: 
            lcd.write_string("Temp: Read Error") 
            
        lcd.crlf() 
        lcd.write_string(f"Pulse: {pulse} bpm") 
     
        # Print status to local console log
        print(f"Readings -> Temp: {temperature if temperature else 'Err'} C | Pulse: {pulse} bpm (Raw: {pulse_raw_val})")

        # Evaluate thresholds for emergency conditions
        if temperature is not None and (temperature < TEMP_THRESHOLD or pulse < PULSE_THRESHOLD): 
            alert_msg = "ALERT: " 
            if temperature < TEMP_THRESHOLD: 
                alert_msg += f"Abnormal Temp: {temperature:.1f} C! " 
            if pulse < PULSE_THRESHOLD: 
                alert_msg += f"Critical Pulse: {pulse} bpm!" 
            
            # Send immediate alert notification
            send_sms(alert_msg) 
     
        # Interval delay before next measurement scan to avoid processor throttling
        time.sleep(2) 

except KeyboardInterrupt:
    print("\nPatient Monitoring System stopped by operator.")
    spi.close()
    lcd.clear()
    lcd.write_string("System Offline")
