#!/usr/bin/env python3
"""
Demo script for speech-to-text functionality in the Fever Proforma Nurse Agent
"""

import sys
import os
from datetime import datetime

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from nurse_agent import FeverProformaNurseAgent

def test_speech_functionality():
    """Test the speech-to-text functionality"""
    
    print("🎤 FEVER PROFORMA NURSE AGENT - SPEECH DEMO")
    print("=" * 60)
    print("Testing speech-to-text functionality...\n")
    
    try:
        # Initialize the nurse agent
        agent = FeverProformaNurseAgent()
        print("✓ API key loaded successfully from .env file\n")
        
        # Test microphone availability
        print("🔍 Testing microphone access...")
        try:
            import speech_recognition as sr
            r = sr.Recognizer()
            mic = sr.Microphone()
            print("✅ Microphone access successful")
            
            # List available microphones
            print("\n🎙️ Available microphones:")
            for i, name in enumerate(sr.Microphone.list_microphone_names()):
                print(f"  {i}: {name}")
            
        except Exception as e:
            print(f"❌ Microphone access failed: {e}")
            print("Please install PyAudio: pip install pyaudio")
            return False
        
        print("\n" + "="*50)
        print("SPEECH INPUT DEMO")
        print("="*50)
        
        # Simulate speech input with sample text (for demo purposes)
        sample_speech = """
        The patient is Rajesh Kumar, a 35-year-old male software engineer from Bangalore. 
        He has been having fever for the past 3 days. The fever started gradually and comes and goes, 
        mostly in the evenings. His maximum temperature was 102 degrees Fahrenheit. 
        He has chills, sweating, fatigue, and headache. He also has a cough with some sputum 
        and a sore throat. He feels very tired. The fever seems to be getting worse. 
        He has no chronic illnesses and no known allergies. He took paracetamol yesterday. 
        He doesn't smoke or drink alcohol. He lives in a good apartment in the city. 
        His office colleague had similar symptoms last week. He had street food about 4 days ago. 
        He's worried about missing work deadlines.
        """
        
        print("📝 Sample patient description (simulating speech input):")
        print("-" * 50)
        print(sample_speech.strip())
        print("-" * 50)
        
        # Extract structured data from the sample speech
        print("\n🔄 Extracting structured data from speech...")
        patient_data = agent.extract_patient_data_from_speech(sample_speech)
        
        # Display extracted data
        print("\n📋 EXTRACTED PATIENT DATA:")
        print("-" * 40)
        key_fields = ['name', 'age', 'gender', 'occupation', 'fever_present', 'duration', 'max_temperature']
        for field in key_fields:
            value = patient_data.get(field, 'Not extracted')
            print(f"{field.replace('_', ' ').title()}: {value}")
        
        # Format for LLM
        formatted_data = agent.format_patient_data_for_llm(patient_data)
        formatted_data += f"\n\nORIGINAL PATIENT DESCRIPTION (from speech):\n{sample_speech.strip()}"
        
        print("\n🤖 GENERATING AI DIAGNOSIS...")
        diagnosis = agent.generate_diagnosis_and_next_steps(formatted_data)
        
        print("\n" + "="*70)
        print("📄 COMPLETE SPEECH-BASED ASSESSMENT")
        print("="*70)
        print(formatted_data)
        print(f"\n{diagnosis}")
        print(f"\nAssessment completed on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*70)
        
        # Save results
        filename = f"speech_demo_assessment_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"{formatted_data}\n\n{diagnosis}\n\nAssessment completed on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        print(f"\n💾 Assessment saved to: {filename}")
        print("\n✅ SPEECH DEMO COMPLETED SUCCESSFULLY!")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during speech demo: {str(e)}")
        return False

def test_live_speech():
    """Test live speech recording (requires microphone)"""
    
    print("\n🎙️ LIVE SPEECH TEST")
    print("=" * 30)
    
    try:
        agent = FeverProformaNurseAgent()
        
        print("This will test actual microphone recording.")
        test_live = input("Do you want to test live speech recording? (y/n): ").lower().strip()
        
        if test_live == 'y':
            print("\n🔴 Starting live speech test...")
            print("You will have 15 seconds to speak.")
            print("Try saying something like: 'The patient is John, age 30, has fever for 2 days'")
            
            input("Press Enter when ready...")
            
            # Record live audio
            speech_text = agent.record_audio(duration=15, prompt="Speak now about the patient...")
            
            if not speech_text.startswith("Error") and not speech_text.startswith("Could not"):
                print(f"\n✅ Live speech captured: {speech_text}")
                
                # Extract data from live speech
                patient_data = agent.extract_patient_data_from_speech(speech_text)
                
                print("\n📋 Extracted from your speech:")
                for key, value in patient_data.items():
                    if value != "Not mentioned" and key not in ['original_speech']:
                        print(f"  {key}: {value}")
            else:
                print(f"\n❌ Live speech test failed: {speech_text}")
        else:
            print("Skipping live speech test.")
            
    except Exception as e:
        print(f"❌ Live speech test error: {e}")

if __name__ == "__main__":
    print("🏥 FEVER PROFORMA SPEECH FUNCTIONALITY DEMO")
    print("=" * 60)
    
    # Run main demo
    success = test_speech_functionality()
    
    if success:
        # Optionally test live speech
        test_live_speech()
    
    print("\n🎉 Demo completed!")
