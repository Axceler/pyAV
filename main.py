#!/usr/bin/env python3
"""
OpenxAV Antivirus - Main Entry Point
"""

import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from core.scanner import Scanner
from monitor.realtime_protection import RealtimeProtection
from quarantine.quarantine_manager import QuarantineManager
from integrations.siem_manager import SIEMManager
from utils.update_service import SignatureUpdateService
from utils.update_scheduler import UpdateScheduler
from utils.config import ConfigManager
from utils.logger import setup_logger
from ui.main_window import MainWindow

def initialize_components():
    """Initialize all antivirus components"""
    # Setup logger
    logger = setup_logger()
    logger.info("Initializing OpenxAV Antivirus")
    
    # Load configuration
    config = ConfigManager()
    
    # Initialize database paths
    db_path = "data/signatures.db"
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    
    # Initialize SIEM Manager
    siem_manager = SIEMManager("config/siem_config.json")
    
    # Initialize Scanner
    enable_heuristics = config.get('scanner.enable_heuristics', True)
    scanner = Scanner(db_path, siem_manager=siem_manager, enable_heuristics=enable_heuristics)
    
    # Initialize Quarantine Manager
    quarantine_manager = QuarantineManager()
    
    # Initialize Real-time Protection
    realtime_protection = RealtimeProtection(scanner, quarantine_manager, siem_manager)
    
    # Initialize Update Service
    update_server_url = config.get('updates.update_server_url', '')
    update_service = SignatureUpdateService(db_path, update_server_url or None)
    
    # Initialize Update Scheduler
    check_interval = config.get('updates.check_interval_hours', 24)
    scheduler = UpdateScheduler(update_service, check_interval_hours=check_interval)
    
    # Start automatic updates if enabled
    if config.get('updates.auto_update', True):
        scheduler.start()
    
    logger.info("All components initialized successfully")
    
    return {
        'scanner': scanner,
        'quarantine_manager': quarantine_manager,
        'realtime_protection': realtime_protection,
        'update_service': update_service,
        'scheduler': scheduler,
        'siem_manager': siem_manager,
        'config': config
    }

def main():
    """Main entry point"""
    try:
        # Initialize components
        components = initialize_components()
        
        # Create and run UI
        app = MainWindow(
            scanner=components['scanner'],
            quarantine_manager=components['quarantine_manager'],
            realtime_protection=components['realtime_protection'],
            update_service=components['update_service'],
            siem_manager=components['siem_manager']
        )
        
        app.run()
        
    except KeyboardInterrupt:
        print("\nShutting down...")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Cleanup
        if 'components' in locals():
            components['scheduler'].stop()
            components['realtime_protection'].stop()
            components['siem_manager'].stop_all()

if __name__ == "__main__":
    main()



