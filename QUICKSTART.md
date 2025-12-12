# Quick Start Guide

## Installation Steps

1. **Install Python 3.9+**
   - Download from https://www.python.org/downloads/
   - Make sure to check "Add Python to PATH" during installation

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize Signature Database** (Optional)
   ```bash
   python init_signatures.py
   ```

4. **Run the Application**
   ```bash
   python main.py
   ```

## First Run

1. **Launch the Application**
   - Run `python main.py`
   - The GUI window will open

2. **Perform a Quick Scan**
   - Click on the "Scan" tab
   - Click "Quick Scan" button
   - Wait for scan to complete

3. **Enable Real-time Protection**
   - Go to "Real-time Protection" tab
   - Click "Enable Protection"
   - Protection will monitor Downloads and Desktop folders

4. **Check for Updates**
   - Go to "Settings" tab
   - Click "Check for Updates"
   - Note: Update server needs to be configured

## Configuration

### SIEM Integration

1. Edit `config/siem_config.json`
2. Add your SIEM server details
3. Set `"enabled": true` for the server you want to use
4. Restart the application

### Signature Updates

1. Edit `config/app_config.json`
2. Set `update_server_url` to your update server URL
3. Configure `check_interval_hours` for automatic updates

## Troubleshooting

### Permission Errors
- Run as Administrator for full system access
- Some features require elevated privileges

### Import Errors
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.9+)

### Database Errors
- Delete `data/signatures.db` and restart
- Run `python init_signatures.py` to reinitialize

### Real-time Protection Not Working
- Check if paths exist
- Verify file system permissions
- Check logs in `logs/openxav.log`

## Features Overview

### Scanning
- **Select File**: Scan individual files
- **Select Folder**: Scan specific directories
- **Quick Scan**: Common locations (Downloads, Desktop, Documents)
- **Full Scan**: Entire system (takes time)

### Quarantine
- View all quarantined files
- Restore false positives
- Delete confirmed threats

### Real-time Protection
- Monitors file system changes
- Scans new/modified files automatically
- Quarantines threats immediately

### Settings
- Configure signature updates
- Enable/disable heuristic analysis
- Test SIEM connections

## Next Steps

1. Configure SIEM integration for enterprise environments
2. Set up signature update server
3. Customize monitored paths
4. Schedule regular scans
5. Review quarantine regularly

## Support

For issues or questions:
- Check README.md for detailed documentation
- Review logs in `logs/openxav.log`
- Open an issue on GitHub

