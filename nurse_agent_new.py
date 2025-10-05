#!/usr/bin/env python3
"""
Enhanced Fever Proforma Nurse Agent with Live Microphone Support
================================================================

This script provides a comprehensive fever assessment system with:
1. Traditional form-based input
2. Live microphone speech recognition
3. Natural language processing
4. AI-powered medical analysis

Usage:
    python nurse_agent_new.py
"""

import sys
import os
from datetime import datetime

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import the core agent functionality
try:
    from speech_simulation_demo import FeverProformaNurseAgent
except ImportError:
    print("❌ Error importing FeverProformaNurseAgent")
    print("Please ensure the nurse agent core is available")
    sys.exit(1)

def main():
    """
    Main function to run the enhanced nurse agent
    """
    print("🏥 Welcome to the Fever Proforma Nurse Agent System")
    print("=" * 55)
    print("🚀 Enhanced with Live Microphone Support")
    print("=" * 55)
    
    try:
        # Initialize the nurse agent
        nurse_agent = FeverProformaNurseAgent()
        print("✅ API key loaded successfully from .env file")
        
        # Check microphone status
        if hasattr(nurse_agent, 'speech_enabled') and nurse_agent.speech_enabled:
            print("🎤 Live microphone detected and ready!")
        else:
            print("📝 Text input mode available")
        
    except ValueError as e:
        print(f"❌ Error: {e}")
        # Fallback to manual input if .env loading fails
        api_key = input("\nPlease enter your OpenAI API key: ")
        if not api_key:
            print("❌ Error: OpenAI API key is required to proceed.")
            return
        nurse_agent = FeverProformaNurseAgent(api_key)
    
    try:
        # Run the flexible assessment
        result = nurse_agent.run_flexible_assessment()
        
        # Display results
        print("\n" + "="*70)
        print("🏥 COMPLETE FEVER PROFORMA ASSESSMENT")
        print("="*70)
        print(result)
        
        # Save to file option
        save_option = input("\n💾 Would you like to save this assessment to a file? (y/n): ")
        if save_option.lower() == 'y':
            filename = f"fever_assessment_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            with open(filename, 'w') as f:
                f.write(result)
            print(f"✅ Assessment saved to: {filename}")
        
        print("\n🎉 Assessment completed successfully!")
            
    except KeyboardInterrupt:
        print("\n\n👋 Assessment interrupted by user. Goodbye!")
    except Exception as e:
        print(f"❌ Error during assessment: {str(e)}")

if __name__ == "__main__":
    main()

def simulate_speech_assessment():
    """Simulate speech-based assessment with sample patient descriptions"""
    
    print("🎤 FEVER PROFORMA NURSE AGENT - SPEECH SIMULATION")
    print("=" * 60)
    print("Demonstrating speech-to-text functionality with sample data...\n")
    
    try:
        # Initialize the nurse agent
        agent = FeverProformaNurseAgent()
        print("✓ API key loaded successfully from .env file\n")
        
        # Sample patient descriptions in natural language
        sample_cases = [
            {
                "name": "Case 1 - Viral Fever",
                "speech": """
                The patient is Anita Patel, a 29-year-old female teacher from Mumbai. 
                She has been having fever for the past 4 days. The fever started gradually 
                and is present mostly in the evenings and nights. Her maximum temperature 
                was 103 degrees Fahrenheit. She has severe chills, profuse sweating, 
                extreme fatigue, and bad headache. She also has muscle pain all over her body.
                She has a dry cough but no sputum, and her throat is very sore. 
                She has nasal congestion with some discharge. The fever is getting worse day by day.
                She has no chronic medical problems and no known allergies. 
                She took paracetamol 650mg twice daily but it's not helping much.
                She doesn't smoke or drink alcohol. She lives in a crowded area of Mumbai.
                Many students in her school had similar fever last week. 
                She had street food from a vendor near her school 5 days ago.
                She's very worried because she has to take care of her elderly mother.
                """
            },
            {
                "name": "Case 2 - Suspected Malaria",
                "speech": """
                This is about Raj Kumar, 42 years old man, works as a security guard.
                He lives in Delhi. He has fever since 6 days now. The fever comes and goes,
                very high at night time, around 104 Fahrenheit. During day he feels okay sometimes.
                He has very bad chills and shivering, then heavy sweating after fever breaks.
                He feels very weak and tired, cannot work properly. He has headache and body pain.
                No cough or throat problems. Sometimes he feels nauseous but no vomiting.
                He has diabetes for 5 years, takes metformin tablets. No other medications.
                He smokes cigarettes, about 10 per day. He drinks alcohol on weekends.
                He works night shifts outdoors, lots of mosquitoes around his workplace.
                He went to visit his village in Uttar Pradesh 2 weeks ago, rural area with many mosquitoes.
                His wife also had fever last week but she recovered with medicines.
                He tried paracetamol but fever keeps coming back.
                """
            }
        ]
        
        for i, case in enumerate(sample_cases, 1):
            print(f"\n{'='*60}")
            print(f"📋 {case['name'].upper()}")
            print(f"{'='*60}")
            
            print("\n📝 Patient Description (simulated speech):")
            print("-" * 50)
            print(case['speech'].strip())
            print("-" * 50)
            
            # Extract structured data
            print(f"\n🔄 Processing Case {i}...")
            patient_data = agent.extract_patient_data_from_speech(case['speech'])
            
            # Show key extracted information
            print(f"\n✅ Key Information Extracted:")
            key_info = {
                'Name': patient_data.get('name', 'Not extracted'),
                'Age': patient_data.get('age', 'Not extracted'),
                'Gender': patient_data.get('gender', 'Not extracted'),
                'Occupation': patient_data.get('occupation', 'Not extracted'),
                'Fever Duration': patient_data.get('duration', 'Not extracted'),
                'Max Temperature': patient_data.get('max_temperature', 'Not extracted'),
                'Key Symptoms': f"Chills: {patient_data.get('chills_shivering', 'No')}, Headache: {patient_data.get('headache', 'No')}, Cough: {patient_data.get('cough', 'No')}"
            }
            
            for key, value in key_info.items():
                print(f"  {key}: {value}")
            
            # Generate diagnosis
            formatted_data = agent.format_patient_data_for_llm(patient_data)
            formatted_data += f"\n\nORIGINAL PATIENT DESCRIPTION:\n{case['speech'].strip()}"
            
            print(f"\n🤖 Generating AI diagnosis for Case {i}...")
            diagnosis = agent.generate_diagnosis_and_next_steps(formatted_data)
            
            print(f"\n📄 DIAGNOSIS AND RECOMMENDATIONS:")
            print("-" * 50)
            # Show first part of diagnosis
            diagnosis_preview = diagnosis[:500] + "..." if len(diagnosis) > 500 else diagnosis
            print(diagnosis_preview)
            print("-" * 50)
            
            # Save individual case
            filename = f"speech_case_{i}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"CASE {i}: {case['name']}\n")
                f.write("="*60 + "\n\n")
                f.write(formatted_data)
                f.write(f"\n\n{diagnosis}")
                f.write(f"\n\nAssessment completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            
            print(f"💾 Case {i} saved to: {filename}")
            
            if i < len(sample_cases):
                input(f"\nPress Enter to continue to Case {i+1}...")
        
        print(f"\n🎉 ALL SPEECH SIMULATION CASES COMPLETED!")
        print(f"Generated {len(sample_cases)} assessments using speech-to-text simulation.")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during speech simulation: {str(e)}")
        return False

def interactive_text_input():
    """Allow user to input patient description as text (simulating speech)"""
    
    print(f"\n🗣️ INTERACTIVE TEXT INPUT (Speech Simulation)")
    print("=" * 50)
    print("You can type a natural language description of a patient")
    print("as if you were speaking to the system.\n")
    
    try:
        agent = FeverProformaNurseAgent()
        
        test_interactive = input("Do you want to try interactive text input? (y/n): ").lower().strip()
        
        if test_interactive == 'y':
            print("\n📝 Please enter a patient description:")
            print("Example: 'The patient is John, 35 years old, has fever for 3 days, temperature 102F, headache, cough...'")
            print("(Type your description and press Enter when done)\n")
            
            user_input = input("Patient description: ").strip()
            
            if user_input:
                print("\n🔄 Processing your input...")
                
                # Extract structured data
                patient_data = agent.extract_patient_data_from_speech(user_input)
                
                # Format and get diagnosis
                formatted_data = agent.format_patient_data_for_llm(patient_data)
                formatted_data += f"\n\nORIGINAL DESCRIPTION:\n{user_input}"
                
                diagnosis = agent.generate_diagnosis_and_next_steps(formatted_data)
                
                print("\n" + "="*70)
                print("📄 YOUR PATIENT ASSESSMENT")
                print("="*70)
                print(formatted_data)
                print(f"\n{diagnosis}")
                print("="*70)
                
                # Save result
                filename = f"interactive_assessment_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(formatted_data)
                    f.write(f"\n\n{diagnosis}")
                    f.write(f"\n\nAssessment completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                
                print(f"\n💾 Your assessment saved to: {filename}")
            else:
                print("No input provided.")
        else:
            print("Skipping interactive input.")
            
    except Exception as e:
        print(f"❌ Interactive input error: {e}")

if __name__ == "__main__":
    print("🏥 FEVER PROFORMA SPEECH FUNCTIONALITY DEMO")
    print("🔊 (Text-based simulation - no microphone required)")
    print("=" * 70)
    
    # Run sample cases
    success = simulate_speech_assessment()
    
    if success:
        # Try interactive input
        interactive_text_input()
    
    print(f"\n{'='*70}")
    print("📋 INSTALLATION NOTE FOR LIVE MICROPHONE:")
    print("To use live microphone recording, install PortAudio first:")
    print("  macOS: brew install portaudio")
    print("  Ubuntu: sudo apt-get install portaudio19-dev")
    print("  Then: pip install pyaudio")
    print("="*70)
    
    print("\n🎉 Speech simulation demo completed!")
