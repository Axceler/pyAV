#!/usr/bin/env python3
"""
Initialize signature database with sample signatures
This is for testing purposes only
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from core.signature_engine import SignatureEngine

def init_sample_signatures():
    """Initialize database with sample signatures"""
    db_path = "data/signatures.db"
    engine = SignatureEngine(db_path)
    
    # Sample signatures (these are example hashes - not real threats)
    sample_signatures = [
        {
            'hash': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',  # Empty file
            'name': 'Test.Virus.Example',
            'type': 'Trojan',
            'severity': 'high'
        },
        {
            'hash': '2c26b46b68ffc68ff99b453c1d30413413422d706483bfa0f98a5e886266e7ae',  # "foo"
            'name': 'Test.Malware.Sample',
            'type': 'Malware',
            'severity': 'medium'
        }
    ]
    
    print("Initializing signature database...")
    added = 0
    for sig in sample_signatures:
        if engine.add_signature(sig['hash'], sig['name'], sig['type'], sig['severity']):
            added += 1
            print(f"Added signature: {sig['name']}")
        else:
            print(f"Signature already exists: {sig['name']}")
    
    total = engine.get_signature_count()
    print(f"\nTotal signatures in database: {total}")
    print("Signature database initialized successfully!")

if __name__ == "__main__":
    init_sample_signatures()

