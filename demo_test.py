#!/usr/bin/env python3
"""
Test script to demonstrate the Fever Proforma Nurse Agent with sample input
"""

import sys
import os
from datetime import datetime

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from nurse_agent import FeverProformaNurseAgent

def simulate_patient_assessment():
    """Simulate a complete patient assessment with realistic data"""
    
    print("🏥 FEVER PROFORMA NURSE AGENT - DEMONSTRATION")
    print("=" * 60)
    print("Running with sample patient data...\n")
    
    try:
        # Initialize the nurse agent
        # First try to load API key from .env with error handling
        from dotenv import load_dotenv
        load_dotenv()
        
        api_key = os.getenv('API_KEY')
        if api_key:
            # Remove quotes if present
            api_key = api_key.strip('"').strip("'")
            agent = FeverProformaNurseAgent(api_key)
        else:
            agent = FeverProformaNurseAgent()
            
        print("✓ API key loaded successfully from .env file\n")
        
        # Sample realistic patient data
        sample_patient_data = {
            'name': 'Priya Sharma',
            'age': '28',
            'gender': 'Female',
            'date': '2025-09-21',
            'occupation': 'Software Engineer',
            'address': 'Whitefield, Bangalore, Karnataka',
            'fever_present': 'Yes',
            'duration': '4 days',
            'onset': 'Gradual',
            'fever_frequency': 'Comes and goes',
            'fever_timing': 'Evening and night',
            'max_temperature': '102.5°F',
            'chills_shivering': 'Yes',
            'sweating': 'Yes',
            'fatigue': 'Yes',
            'headache': 'Yes',
            'muscle_pain': 'Yes',
            'joint_pain': 'No',
            'rash': 'No',
            'cough': 'Yes',
            'sputum_present': 'Yes',
            'sore_throat': 'Yes',
            'nasal_discharge': 'Yes',
            'abdominal_pain': 'No',
            'nausea_vomiting': 'No',
            'diarrhea': 'No',
            'urinary_symptoms': 'No',
            'fever_progression': 'Worsening',
            'chronic_illnesses': 'None',
            'previous_fever_infections': 'Common cold 3 months ago',
            'allergies': 'No known allergies',
            'current_medications': 'None',
            'fever_treatment_history': 'Paracetamol 650mg twice daily for 2 days',
            'smoking': 'No',
            'alcohol': 'Occasionally',
            'travel_history': 'No recent travel outside Bangalore',
            'living_conditions': 'Apartment in tech park area, good sanitation',
            'contact_with_sick': 'Yes, office colleague had similar symptoms last week',
            'mosquito_exposure': 'Moderate exposure during evening walks in park',
            'contaminated_food_water': 'Had street food 5 days ago',
            'additional_notes': 'Works in AC office, feels worse in evenings, concerned about work deadlines'
        }
        
        print("📋 SAMPLE PATIENT DATA:")
        print("-" * 40)
        print(f"Name: {sample_patient_data['name']}")
        print(f"Age: {sample_patient_data['age']} years old")
        print(f"Occupation: {sample_patient_data['occupation']}")
        print(f"Chief Complaint: Fever for {sample_patient_data['duration']}")
        print(f"Key Symptoms: Fever ({sample_patient_data['max_temperature']}), Cough with sputum, Headache, Fatigue")
        print(f"Exposure: Office colleague with similar symptoms, street food 5 days ago")
        print("-" * 40)
        
        # Format data for LLM
        formatted_data = agent.format_patient_data_for_llm(sample_patient_data)
        
        print("\n🤖 SENDING TO AI FOR ANALYSIS...")
        print("Generating provisional diagnosis and next steps...\n")
        
        # Generate diagnosis and next steps
        diagnosis_and_steps = agent.generate_diagnosis_and_next_steps(formatted_data)
        
        # Create complete assessment
        final_output = f"""
{formatted_data}

{diagnosis_and_steps}

Assessment completed on: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
"""
        
        print("=" * 80)
        print("📄 COMPLETE FEVER PROFORMA ASSESSMENT RESULT")
        print("=" * 80)
        print(final_output)
        print("=" * 80)
        
        # Save to file
        filename = f"demo_assessment_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(final_output)
        
        print(f"\n💾 Assessment saved to: {filename}")
        print("\n✅ DEMONSTRATION COMPLETED SUCCESSFULLY!")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during demonstration: {str(e)}")
        return False

if __name__ == "__main__":
    simulate_patient_assessment()
