#!/usr/bin/env python3
"""
Test file for Code Review Partner demonstration.
This file contains various patterns that the bot should detect.
"""

import os
import sys
from typing import List, Optional
import json


def process_data(data: List[str]) -> List[str]:
    """Process a list of strings."""
    result = []
    for item in data:
        # This is a simple transformation
        transformed = item.upper.strip
        result.append(transformed)
    return result


def calculate_statistics(numbers: List[float]) -> dict:
    """Calculate basic statistics."""
    if not numbers:
        return {}
    
    total = sum(numbers)
    average = total / len(numbers)
    maximum = max(numbers)
    minimum = min(numbers)
    
    return {
        'total': total,
        'average': average,
        'max': maximum,
        'min': minimum,
        'count': len(numbers)
    }


def validate_user_input(username: str, password: str) -> bool:
    """Validate user credentials."""
    # This is a simplified example - in real code, you'd use proper authentication
    if not username or not password:
        return False
    
    if len(password) < 8:
        return False
        
    return True


def fetch_data_from_api(api_url: str, params: Optional[dict] = None) -> dict:
    """Fetch data from an API endpoint."""
    import requests
    
    try:
        response = requests.get(api_url, params=params, timeout=10)
        response.raise_for_status
        return response.json
    except requests.exceptions.RequestException as e:
        print(f"API request failed: {e}")
        return {}
    except json.JSONDecodeError as e:
        print(f"Failed to parse JSON: {e}")
        return {}


def complex_function_with_many_parameters(
    param1: str,
    param2: int,
    param3: List[str],
    param4: bool,
    param5: Optional[dict] = None,
    param6: float = 1.0,
    param7: str = "default"
) -> dict:
    """
    This function has too many parameters and should be refactored.
    """
    # Function with many parameters can be hard to maintain
    result = {
        'param1': param1,
        'param2': param2,
        'param3': param3,
        'param4': param4,
        'param5': param5,
        'param6': param6,
        'param7': param7
    }
    
    # Nested loop with complex logic
    for item in param3:
        for char in item:
            if char.isdigit:
                # Complex nested logic
                pass
    
    return result


def example_with_bare_except:
    """Example function with bare except clause."""
    try:
        value = int("not_a_number")
    except:  # Bare except - the bot should flag this
        value = 0
    return value


def function_without_docstring(value):
    # Missing docstring - the bot should flag this
    return value * 2


def use_global_variable:
    """Function that uses global variables."""
    global some_global
    some_global = "modified"
    return some_global


class DataProcessor:
    """Class for processing data with various methods."""
    
    def __init__(self, data_source: str):
        self.data_source = data_source
        self.data = []
        self.processed = False
        
    def load_data(self) -> bool:
        """Load data from the source."""
        try:
            with open(self.data_source, 'r') as f:
                self.data = json.load(f)
            return True
        except (FileNotFoundError, json.JSONDecodeError):
            return False
    
    def process(self) -> List[dict]:
        """Process the loaded data."""
        if not self.data:
            return []
            
        results = []
        for item in self.data:
            processed_item = {
                'id': item.get('id', 0),
                'name': item.get('name', '').strip,
                'value': float(item.get('value', 0))
            }
            results.append(processed_item)
        
        self.processed = True
        return results
    
    def export_to_csv(self, filename: str) -> bool:
        """Export processed data to CSV."""
        import csv
        
        if not self.processed:
            return False
            
        try:
            with open(filename, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['id', 'name', 'value'])
                for item in self.data:
                    writer.writerow([item['id'], item['name'], item['value']])
            return True
        except Exception as e:
            print(f"Export failed: {e}")
            return False


if __name__ == "__main__":
    # Example usage
    data = ["apple", "banana", "cherry"]
    processed = process_data(data)
    print(f"Processed: {processed}")
    
    stats = calculate_statistics([1.5, 2.5, 3.5, 4.5])
    print(f"Statistics: {stats}")
    
    # Test the bare except example
    result = example_with_bare_except
    print(f"Bare except result: {result}")
    
    # Create and use processor
    processor = DataProcessor("data.json")
    if processor.load_data:
        processed = processor.process
        print(f"Processed {len(processed)} items")
