#!/usr/bin/env python3
"""
Live Microphone Demo for Nurse Agent
=====================================

This script demonstrates the live microphone functionality of the fever proforma nurse agent.
It shows how to:
1. Record audio from the microphone
2. Convert speech to text
3. Extract structured medical data
4. Generate AI-powered diagnosis

Usage:
    python live_microphone_demo.py
"""

from nurse_agent import FeverProformaNurseAgent
from datetime import datetime
import os

def main():
    print("🎤 LIVE MICROPHONE DEMO - Fever Proforma Nurse Agent")
    print("=" * 60)
    
    try:
        # Initialize the nurse agent
        nurse_agent = FeverProformaNurseAgent()
        print("✅ Nurse agent initialized successfully")
        
        # Check if speech is available
        if nurse_agent.speech_enabled:
            print("✅ Live microphone detected and ready")
        else:
            print("❌ Live microphone not available")
            return
        
        print("\n🗣️ SPEECH INPUT DEMONSTRATION")
        print("-" * 40)
        
        print("\n📋 You can describe a patient case in natural language.")
        print("Example: 'Patient Maria, 35 years old, female, has fever for 3 days, temperature 102F, headache, fatigue...'")
        
        # Get user confirmation
        input("\nPress Enter when ready to record (or Ctrl+C to exit)...")
        
        # Record audio
        print("\n🎤 Recording patient information...")
        speech_text = nurse_agent.record_audio(duration=30, prompt="Describe the patient's condition")
        
        if speech_text.startswith("Error") or speech_text.startswith("Could not"):
            print(f"❌ {speech_text}")
            return
        
        print(f"\n✅ Recorded: {len(speech_text)} characters")
        print(f"📝 Transcription: {speech_text[:200]}{'...' if len(speech_text) > 200 else ''}")
        
        # Extract structured data
        print("\n🧠 Extracting structured medical data...")
        patient_data = nurse_agent.extract_patient_data_from_speech(speech_text)
        
        # Display key extracted information
        print("\n📊 EXTRACTED PATIENT DATA:")
        print("-" * 30)
        print(f"Name: {patient_data.get('name', 'Not provided')}")
        print(f"Age: {patient_data.get('age', 'Not provided')}")
        print(f"Gender: {patient_data.get('gender', 'Not provided')}")
        print(f"Fever Present: {patient_data.get('fever_present', 'Not provided')}")
        print(f"Duration: {patient_data.get('duration', 'Not provided')}")
        
        # Format data for AI analysis
        formatted_data = nurse_agent.format_patient_data_for_llm(patient_data)
        if 'original_speech' in patient_data:
            formatted_data += f"\n\nORIGINAL PATIENT DESCRIPTION:\n{patient_data['original_speech']}"
        
        # Generate AI diagnosis
        print("\n🤖 Generating AI diagnosis...")
        diagnosis = nurse_agent.generate_diagnosis_and_next_steps(formatted_data)
        
        # Display complete assessment
        print("\n" + "=" * 60)
        print("🏥 COMPLETE MEDICAL ASSESSMENT")
        print("=" * 60)
        
        final_output = f"""
{formatted_data}

{diagnosis}

Assessment completed on: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
"""
        
        print(final_output)
        
        # Save option
        save = input("\n💾 Save assessment to file? (y/n): ")
        if save.lower() == 'y':
            filename = f"live_assessment_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            with open(filename, 'w') as f:
                f.write(final_output)
            print(f"✅ Assessment saved to: {filename}")
        
        print("\n🎉 Live microphone demo completed successfully!")
        
    except KeyboardInterrupt:
        print("\n\n👋 Demo interrupted by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()
