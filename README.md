# IoT App – TTN MQTT Client (WIP)

Desktop application written in **Python (Tkinter)** intended to connect to **The Things Network (TTN)** using **secure MQTT (TLS)**, receive IoT data in real time, and store it locally for further analysis.

⚠️ **Project status: early stage / work in progress**

---

## Project Goal

This project was started with the intention to:

- Connect to **The Things Network (TTN)** via **MQTT over TLS**
- Authenticate using:
  - **Application ID**
  - **TTN Access / Account Key**
  - **CA certificate (`mqtt-ca.pem`)**
- Subscribe to TTN MQTT topics
- Receive data from LoRaWAN devices
- Store incoming data in a local database
- Provide a simple desktop GUI for configuration and monitoring

---

## Project Structure

```
.
├── main.py                  # Application entry point
├── application.py           # Tkinter GUI and layout
├── certificates/
│   └── mqtt-ca.pem          # CA certificate for secure MQTT connection
└── README.md
```

---

## Current State

### Implemented

- Full-screen desktop window using Tkinter
- Tab-based UI (`ttk.Notebook`)
- Input fields for:
  - TTN Application ID
  - TTN Access / Account Key
- Basic project structure with separation between launcher and UI
- TLS certificate already included for future MQTT connection

---

### Not Implemented Yet

#### MQTT Connectivity
- Integration of `paho-mqtt`
- Secure connection to TTN MQTT brokers
- Topic subscription
- Reconnection and error handling
- Actual usage of `mqtt-ca.pem` for TLS

#### Data Reception
- `on_message` callbacks
- Payload decoding (JSON / Base64)
- Multi-device message handling

#### Data Persistence
- Database creation
- Message storage
- Backend selection (DBF was initially planned, SQLite is recommended)

#### User Interface
- Functional buttons (currently commented out)
- Connection status indicators
- Event / message logs
- Input validation

#### Architecture
- Clear separation between:
  - UI
  - MQTT logic
  - storage layer
- External configuration files (`.ini` / `.env`)

---

## Certificates

This project requires a **CA certificate** to establish a secure **MQTT (TLS)** connection with The Things Network.

The actual certificate file is **not included** in the repository and must be provided by the user.

To set it up:

1. Obtain the official TTN MQTT CA certificate  
2. Place it in the following location:

    certificates/mqtt-ca.pem

An example placeholder is provided at:

    certificates/mqtt-ca.pem.example

### `mqtt-ca.pem`

This file is a **root CA certificate** used to:

- Establish secure MQTT connections (TLS, port 8883)
- Verify the identity of TTN MQTT brokers
- Protect against man-in-the-middle attacks

⚠️ The certificate is currently **not yet used** by the codebase, but it is required for the planned MQTT integration.

---

## Recommended Next Steps

1. Install MQTT dependency:
   ```bash
   pip install paho-mqtt
   ```

2. Implement secure MQTT connection:
   - `tls_set(ca_certs="certificates/mqtt-ca.pem")`
   - `username_pw_set(Application ID, Access Key)`

3. Define and implement a database schema (SQLite recommended)

4. Connect GUI buttons to actual functionality

5. Add logging and proper error handling

---

## Final Notes

This repository currently provides a **GUI foundation**, not a complete IoT application.

The presence of the MQTT CA certificate strongly indicates that the original intent was to **connect securely to TTN and process real IoT data**, but that logic has not yet been implemented.
