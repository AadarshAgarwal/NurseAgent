#!/usr/bin/env python3
"""
Simple test runner for the Fever Proforma Nurse Agent
This script can be used to run tests without external dependencies
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def run_basic_tests():
    """Run basic functionality tests without mocking external APIs."""
    
    print("🧪 RUNNING BASIC NURSE AGENT TESTS")
    print("=" * 50)
    
    try:
        from nurse_agent import FeverProformaNurseAgent
        print("✅ Successfully imported FeverProformaNurseAgent")
    except ImportError as e:
        print(f"❌ Failed to import FeverProformaNurseAgent: {e}")
        return False
    
    # Test 1: Initialization with API key
    print("\n📋 Test 1: Initialization")
    try:
        agent = FeverProformaNurseAgent("test-api-key")
        print("✅ Agent initialization with API key: PASSED")
    except Exception as e:
        print(f"❌ Agent initialization failed: {e}")
        return False
    
    # Test 2: Patient data formatting
    print("\n📋 Test 2: Patient Data Formatting")
    try:
        sample_data = {
            'name': 'Test Patient',
            'age': '30',
            'gender': 'Male',
            'fever_present': 'Yes',
            'duration': '3 days',
            'additional_notes': 'Test case'
        }
        
        formatted = agent.format_patient_data_for_llm(sample_data)
        
        # Check if key information is present
        assert 'Test Patient' in formatted, "Patient name not found"
        assert '30' in formatted, "Patient age not found"
        assert 'Male' in formatted, "Patient gender not found"
        assert 'Test case' in formatted, "Additional notes not found"
        
        print("✅ Patient data formatting: PASSED")
        
    except Exception as e:
        print(f"❌ Patient data formatting failed: {e}")
        return False
    
    # Test 3: Handling missing data
    print("\n📋 Test 3: Missing Data Handling")
    try:
        minimal_data = {'name': 'Minimal Patient'}
        formatted = agent.format_patient_data_for_llm(minimal_data)
        
        # Should handle missing fields gracefully
        assert 'Minimal Patient' in formatted, "Patient name not found"
        assert 'Not provided' in formatted, "Missing data not handled"
        
        print("✅ Missing data handling: PASSED")
        
    except Exception as e:
        print(f"❌ Missing data handling failed: {e}")
        return False
    
    # Test 4: Special characters handling
    print("\n📋 Test 4: Special Characters")
    try:
        special_data = {
            'name': 'José María García',
            'address': '123 Main St., Apt #4B',
            'additional_notes': 'Patient says: "I feel terrible!" & more...'
        }
        
        formatted = agent.format_patient_data_for_llm(special_data)
        
        assert 'José María García' in formatted, "Special characters in name not handled"
        assert 'Apt #4B' in formatted, "Special characters in address not handled"
        
        print("✅ Special characters handling: PASSED")
        
    except Exception as e:
        print(f"❌ Special characters handling failed: {e}")
        return False
    
    print("\n🎉 ALL BASIC TESTS PASSED!")
    print("=" * 50)
    return True

def run_integration_test():
    """Run a mock integration test with sample data."""
    
    print("\n🔗 RUNNING INTEGRATION TEST")
    print("=" * 30)
    
    try:
        from nurse_agent import FeverProformaNurseAgent
        
        # Create agent with dummy API key for testing
        agent = FeverProformaNurseAgent("test-integration-key")
        
        # Sample comprehensive patient data
        sample_patient_data = {
            'name': 'Integration Test Patient',
            'age': '42',
            'gender': 'Female',
            'date': '2025-09-21',
            'occupation': 'Teacher',
            'address': 'Chennai, Tamil Nadu',
            'fever_present': 'Yes',
            'duration': '5 days',
            'onset': 'Gradual',
            'fever_frequency': 'Comes and goes',
            'fever_timing': 'Evening',
            'max_temperature': '102°F',
            'chills_shivering': 'Yes',
            'sweating': 'Yes',
            'fatigue': 'Yes',
            'headache': 'Yes',
            'muscle_pain': 'No',
            'joint_pain': 'Yes',
            'rash': 'No',
            'cough': 'Yes',
            'sputum_present': 'No',
            'sore_throat': 'No',
            'nasal_discharge': 'Yes',
            'abdominal_pain': 'No',
            'nausea_vomiting': 'No',
            'diarrhea': 'No',
            'urinary_symptoms': 'No',
            'fever_progression': 'Worsening',
            'chronic_illnesses': 'Diabetes Type 2',
            'previous_fever_infections': 'Viral fever 6 months ago',
            'allergies': 'No known allergies',
            'current_medications': 'Metformin 500mg twice daily',
            'fever_treatment_history': 'Paracetamol 650mg',
            'smoking': 'No',
            'alcohol': 'No',
            'travel_history': 'No recent travel',
            'living_conditions': 'Urban, good sanitation',
            'contact_with_sick': 'Yes, several students in class had fever',
            'mosquito_exposure': 'Moderate, during evening walks',
            'contaminated_food_water': 'No',
            'additional_notes': 'School teacher, concerned about spreading to students'
        }
        
        # Test data formatting
        formatted_data = agent.format_patient_data_for_llm(sample_patient_data)
        
        print("✅ Successfully formatted comprehensive patient data")
        print(f"📊 Data length: {len(formatted_data)} characters")
        
        # Check key sections are present
        required_sections = [
            'PATIENT INFORMATION',
            'CHIEF COMPLAINT',
            'HISTORY OF PRESENTING ILLNESS',
            'PAST MEDICAL HISTORY',
            'MEDICATION HISTORY',
            'SOCIAL HISTORY',
            'EXPOSURE HISTORY',
            'ADDITIONAL NOTES'
        ]
        
        for section in required_sections:
            if section in formatted_data:
                print(f"✅ {section}: Present")
            else:
                print(f"❌ {section}: Missing")
                return False
        
        print("\n🎉 INTEGRATION TEST PASSED!")
        print("📝 Sample formatted output (first 500 chars):")
        print("-" * 50)
        print(formatted_data[:500] + "..." if len(formatted_data) > 500 else formatted_data)
        print("-" * 50)
        
        return True
        
    except Exception as e:
        print(f"❌ Integration test failed: {e}")
        return False

def main():
    """Main test runner function."""
    
    print("🏥 FEVER PROFORMA NURSE AGENT - TEST SUITE")
    print("=" * 60)
    print("Running comprehensive tests for the nurse agent system...")
    print()
    
    # Run basic tests
    basic_passed = run_basic_tests()
    
    if basic_passed:
        # Run integration test
        integration_passed = run_integration_test()
        
        if integration_passed:
            print("\n🎊 ALL TESTS COMPLETED SUCCESSFULLY!")
            print("The nurse agent system is ready for use.")
            return 0
        else:
            print("\n⚠️  Integration tests failed.")
            return 1
    else:
        print("\n❌ Basic tests failed.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
