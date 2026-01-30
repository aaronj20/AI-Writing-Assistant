#!/usr/bin/env python3
"""
Example test cases for AI Writing Coach API
Run this after starting the backend server
"""

import requests
import json
from typing import Dict, Any

API_URL = "http://localhost:5000/api/writing"

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    END = '\033[0m'

def print_section(title: str):
    print(f"\n{Colors.BLUE}{'='*60}")
    print(f"{title}")
    print(f"{'='*60}{Colors.END}\n")

def print_success(msg: str):
    print(f"{Colors.GREEN}✓ {msg}{Colors.END}")

def print_error(msg: str):
    print(f"{Colors.RED}✗ {msg}{Colors.END}")

def print_info(msg: str):
    print(f"{Colors.YELLOW}ℹ {msg}{Colors.END}")

def test_health_check():
    """Test the health check endpoint"""
    print_section("Test 1: Health Check")
    
    try:
        response = requests.get(f"{API_URL}/health")
        if response.status_code == 200:
            print_success("Health check passed")
            print(f"Response: {response.json()}")
        else:
            print_error(f"Health check failed with status {response.status_code}")
    except Exception as e:
        print_error(f"Connection failed: {e}")

def test_analyze_good_writing():
    """Test analyzing well-written text"""
    print_section("Test 2: Analyze Good Writing")
    
    text = """
    Artificial intelligence has revolutionized multiple industries over the past decade. 
    From healthcare to finance, AI technologies are enhancing efficiency and creating new opportunities. 
    Machine learning models can now analyze vast datasets to identify patterns and make predictions 
    with remarkable accuracy. As we move forward, responsible AI development will be crucial to 
    ensure these technologies benefit society as a whole.
    """
    
    try:
        response = requests.post(f"{API_URL}/analyze", json={"text": text})
        
        if response.status_code == 200:
            feedback = response.json()
            print_success("Analysis completed")
            
            print(f"\nOverall Score: {feedback['overall_score']}/10")
            print(f"Summary: {feedback['summary']}")
            
            print("\nDetailed Scores:")
            for area in ['clarity', 'tone', 'grammar', 'ai_native']:
                score = feedback[area]['score']
                print(f"  • {area.upper()}: {score}/10")
                print(f"    Feedback: {feedback[area]['feedback'][:80]}...")
        else:
            print_error(f"Analysis failed: {response.text}")
    except Exception as e:
        print_error(f"Request failed: {e}")

def test_analyze_poor_writing():
    """Test analyzing poorly-written text"""
    print_section("Test 3: Analyze Poor Writing")
    
    text = "the quick brown fox jumps. also the dog was lazy. AI is good. very good. I like it."
    
    try:
        response = requests.post(f"{API_URL}/analyze", json={"text": text})
        
        if response.status_code == 200:
            feedback = response.json()
            print_success("Analysis completed")
            
            print(f"\nOverall Score: {feedback['overall_score']}/10")
            print(f"Summary: {feedback['summary']}")
            
            print("\nAreas for Improvement:")
            for area in ['clarity', 'tone', 'grammar', 'ai_native']:
                score = feedback[area]['score']
                if score < 7:
                    print(f"  • {area.upper()}: {score}/10 (needs work)")
        else:
            print_error(f"Analysis failed: {response.text}")
    except Exception as e:
        print_error(f"Request failed: {e}")

def test_refine_clarity():
    """Test refinement for clarity"""
    print_section("Test 4: Refine for Clarity")
    
    text = "The implementation of machine learning algorithms requires consideration of multiple variables and factors."
    
    try:
        response = requests.post(
            f"{API_URL}/refine",
            json={"text": text, "area": "clarity"}
        )
        
        if response.status_code == 200:
            refinement = response.json()
            print_success("Refinement completed")
            
            if 'suggestions' in refinement and refinement['suggestions']:
                print(f"\nNumber of suggestions: {len(refinement['suggestions'])}")
                
                for i, suggestion in enumerate(refinement['suggestions'][:2], 1):
                    print(f"\nSuggestion {i}:")
                    print(f"  Original: {suggestion['original']}")
                    print(f"  Improved: {suggestion['improved']}")
                    print(f"  Why: {suggestion['explanation']}")
        else:
            print_error(f"Refinement failed: {response.text}")
    except Exception as e:
        print_error(f"Request failed: {e}")

def test_refine_tone():
    """Test refinement for tone"""
    print_section("Test 5: Refine for Tone")
    
    text = "you must immediately implement this solution or everything will fail"
    
    try:
        response = requests.post(
            f"{API_URL}/refine",
            json={"text": text, "area": "tone"}
        )
        
        if response.status_code == 200:
            refinement = response.json()
            print_success("Refinement completed")
            
            if 'rewritten_text' in refinement:
                print(f"\nRewritten Text:")
                print(f"{refinement['rewritten_text']}")
        else:
            print_error(f"Refinement failed: {response.text}")
    except Exception as e:
        print_error(f"Request failed: {e}")

def test_error_cases():
    """Test error handling"""
    print_section("Test 6: Error Handling")
    
    # Empty text
    print_info("Testing empty text...")
    response = requests.post(f"{API_URL}/analyze", json={"text": ""})
    if response.status_code == 400:
        print_success("Empty text correctly rejected")
    else:
        print_error("Empty text not handled properly")
    
    # Missing text field
    print_info("Testing missing text field...")
    response = requests.post(f"{API_URL}/analyze", json={})
    if response.status_code == 400:
        print_success("Missing field correctly rejected")
    else:
        print_error("Missing field not handled properly")
    
    # Too long text
    print_info("Testing oversized text...")
    long_text = "word " * 2000  # Creates ~10k word text
    response = requests.post(f"{API_URL}/analyze", json={"text": long_text})
    if response.status_code == 400:
        print_success("Oversized text correctly rejected")
    else:
        print_error("Oversized text not handled properly")
    
    # Invalid area
    print_info("Testing invalid refinement area...")
    response = requests.post(
        f"{API_URL}/refine",
        json={"text": "test", "area": "invalid"}
    )
    if response.status_code == 400:
        print_success("Invalid area correctly rejected")
    else:
        print_error("Invalid area not handled properly")

def run_all_tests():
    """Run all tests"""
    print(f"\n{Colors.YELLOW}")
    print("╔══════════════════════════════════════════════════════════╗")
    print("║     AI Writing Coach - API Test Suite                    ║")
    print("║     Make sure the backend is running on :5000            ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print(f"{Colors.END}")
    
    tests = [
        test_health_check,
        test_analyze_good_writing,
        test_analyze_poor_writing,
        test_refine_clarity,
        test_refine_tone,
        test_error_cases,
    ]
    
    for test in tests:
        try:
            test()
        except Exception as e:
            print_error(f"Test failed with exception: {e}")
    
    print_section("All Tests Completed")
    print(f"{Colors.GREEN}✓ Test suite finished!{Colors.END}")
    print("Check the results above and verify the API is working correctly.\n")

if __name__ == "__main__":
    run_all_tests()
