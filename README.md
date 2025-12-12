# OpenxAV - Open Source Antivirus for Windows

A comprehensive antivirus application built with Python for Windows systems, featuring real-time protection, heuristic analysis, cloud signature updates, and SIEM integration.

## Features

### Phase 1: Core Scanner ✅
- **File Scanning Engine**: Fast and efficient file scanning
- **Signature Matching**: Hash-based threat detection
- **File Type Detection**: Automatic file type identification

### Phase 2: Real-time Protection ✅
- **File System Watcher**: Monitors file system changes in real-time
- **Process Monitoring**: Tracks running processes for suspicious activity
- **Auto-quarantine**: Automatically isolates detected threats

### Phase 3: UI & Management ✅
- **Scan Interface**: User-friendly scanning interface with progress tracking
- **Quarantine Management**: View, restore, or delete quarantined files
- **Settings**: Configure antivirus behavior and preferences

### Phase 4: Advanced Features ✅
- **Heuristic Analysis**: Behavioral threat detection
- **Cloud Signature Updates**: Automatic signature database updates
- **Scheduled Scans**: Automated periodic scanning
- **SIEM Integration**: Send threat data to Security Information and Event Management systems

## Installation

### Prerequisites
- Python 3.9 or higher
- Windows 10/11
- Administrator privileges (for real-time protection)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/OpenxAV.git
cd OpenxAV
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python main.py
```

## Usage

### Quick Start

1. **Launch the Application**: Run `python main.py`
2. **Perform a Quick Scan**: Click "Quick Scan" to scan common locations
3. **Enable Real-time Protection**: Go to "Real-time Protection" tab and click "Enable Protection"
4. **Check for Updates**: Go to "Settings" tab and click "Check for Updates"

### Scanning

- **Select File**: Scan a specific file
- **Select Folder**: Scan a specific directory
- **Quick Scan**: Scan Downloads, Desktop, and Documents folders
- **Full Scan**: Scan entire system (may take a long time)

### Quarantine Management

- View all quarantined files in the "Quarantine" tab
- Restore files if they were falsely detected
- Delete files permanently if confirmed as threats

### Real-time Protection

- Enable/disable real-time monitoring
- Add custom paths to monitor
- View monitored paths

### Settings

- **Signature Updates**: Configure automatic updates
- **Heuristic Analysis**: Enable/disable behavioral detection
- **SIEM Integration**: Configure SIEM connections

## Configuration

### SIEM Configuration

Edit `config/siem_config.json` to configure SIEM integration:

```json
{
  "siem_servers": [
    {
      "name": "Primary SIEM",
      "enabled": true,
      "format": "cef",
      "protocol": "tcp",
      "host": "siem.example.com",
      "port": 514,
      "batch_size": 100,
      "batch_interval": 5
    }
  ]
}
```

### Application Configuration

Edit `config/app_config.json` to configure application settings:

```json
{
  "scanner": {
    "enable_heuristics": true,
    "scan_timeout": 300
  },
  "realtime": {
    "enabled": false,
    "monitor_paths": [],
    "process_monitoring": true
  },
  "quarantine": {
    "auto_quarantine": true,
    "max_size_mb": 1000
  },
  "updates": {
    "auto_update": true,
    "check_interval_hours": 24,
    "update_server_url": ""
  }
}
```

## Architecture

```
OpenxAV/
├── src/
│   ├── core/              # Core scanning engine
│   ├── monitor/           # Real-time protection
│   ├── quarantine/       # Quarantine management
│   ├── ui/               # User interface
│   ├── integrations/     # SIEM integration
│   └── utils/            # Utilities and helpers
├── data/                 # Signature database and quarantine
├── config/              # Configuration files
└── logs/                # Application logs
```

## Supported SIEM Formats

- **CEF** (Common Event Format)
- **Syslog** (RFC 3164/5424)
- **JSON**
- **Splunk HEC** (HTTP Event Collector)
- **QRadar**
- **ArcSight**

## Security Considerations

- Always use HTTPS for signature updates
- Verify SIEM server certificates
- Run with appropriate permissions
- Regularly update signature database
- Review quarantined files before deletion

## Development

### Running Tests

```bash
python -m pytest tests/
```

### Adding Signatures

```python
from src.core.signature_engine import SignatureEngine

engine = SignatureEngine("data/signatures.db")
engine.add_signature(
    hash_value="abc123...",
    name="Trojan.Win32.Example",
    threat_type="Trojan",
    severity="high"
)
```

## License

MIT License - See LICENSE file for details

## Contributing

Contributions are welcome! Please read CONTRIBUTING.md for guidelines.

## Support

For issues and questions, please open an issue on GitHub.

## Disclaimer

This software is provided "as is" without warranty. Use at your own risk. Always maintain backups and use additional security measures.

