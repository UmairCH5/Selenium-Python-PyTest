"""Utility module for reading and writing CSV test data."""
from __future__ import annotations

import csv
import random
import string
from pathlib import Path
from typing import List, Dict


def read_csv_data(file_path: str) -> List[Dict[str, str]]:
    """
    Read CSV file and return list of dictionaries.
    
    Args:
        file_path: Path to the CSV file
        
    Returns:
        List of dictionaries where keys are column names and values are row data
        
    Example:
        data = read_csv_data("testdata/userdata.csv")
        username = data[0]["username"]
        password = data[0]["password"]
    """
    csv_path = Path(file_path)
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {file_path}")
    
    data = []
    with open(csv_path, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    
    return data


def get_user_credentials(file_path: str = "testdata/userdata.csv") -> tuple[str, str]:
    """
    Get username and password from CSV file.
    
    Args:
        file_path: Path to the CSV file (default: testdata/userdata.csv)
        
    Returns:
        Tuple of (username, password) from the first row
    """
    data = read_csv_data(file_path)
    if not data:
        raise ValueError(f"No data found in CSV file: {file_path}")
    
    first_row = data[0]
    username = first_row.get("username", "")
    password = first_row.get("password", "")
    
    if not username or not password:
        raise ValueError(f"Missing username or password in CSV file: {file_path}")
    
    return username, password


def generate_random_username(prefix: str = "User", length: int = 8) -> str:
    """
    Generate a random username.
    
    Args:
        prefix: Prefix for the username (default: "User")
        length: Length of random suffix (default: 8)
        
    Returns:
        Random username string
    """
    random_suffix = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    return f"{prefix}{random_suffix}"


def generate_random_password(length: int = 10) -> str:
    """
    Generate a random password.
    
    Args:
        length: Length of password (default: 10)
        
    Returns:
        Random password string
    """
    # Use letters, digits, and some special characters
    chars = string.ascii_letters + string.digits + "!@#$%"
    return ''.join(random.choices(chars, k=length))


def write_user_credentials(username: str, password: str, file_path: str = "testdata/userdata.csv"):
    """
    Write username and password to CSV file (overwrites existing data).
    
    Args:
        username: Username to write
        password: Password to write
        file_path: Path to the CSV file (default: testdata/userdata.csv)
    """
    csv_path = Path(file_path)
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(csv_path, 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=['username', 'password'])
        writer.writeheader()
        writer.writerow({'username': username, 'password': password})


def generate_and_save_credentials(file_path: str = "testdata/userdata.csv") -> tuple[str, str]:
    """
    Generate random credentials and save them to CSV file.
    
    Args:
        file_path: Path to the CSV file (default: testdata/userdata.csv)
        
    Returns:
        Tuple of (username, password) that were generated and saved
    """
    username = generate_random_username()
    password = generate_random_password()
    write_user_credentials(username, password, file_path)
    return username, password

