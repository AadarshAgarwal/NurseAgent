#!/usr/bin/env python3
"""
Gradio Web UI for the Fever Proforma Nurse Agent
"""

import gradio as gr
import sys
import os
from datetime import datetime
from typing import Dict, Any, Tuple

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from nurse_agent import FeverProformaNurseAgent

class FeverProformaUI:
    def __init__(self):
        """Initialize the UI with the nurse agent"""
        try:
            self.agent = FeverProformaNurseAgent()
            self.api_status = "✅ API Key loaded successfully"
        except Exception as e:
            self.agent = None
            self.api_status = f"❌ Error loading API key: {str(e)}"
    
    def process_assessment(self, 
                          # Patient Information
                          name, age, gender, occupation, address,
                          # Chief Complaint
                          fever_present, duration, onset,
                          # Fever Characteristics
                          fever_frequency, fever_timing, max_temperature,
                          # Associated Symptoms
                          chills_shivering, sweating, fatigue, headache, muscle_pain,
                          joint_pain, rash, rash_description, cough, sputum_present,
                          sore_throat, nasal_discharge, abdominal_pain, nausea_vomiting,
                          diarrhea, urinary_symptoms,
                          # Progression
                          fever_progression,
                          # Medical History
                          chronic_illnesses, previous_fever_infections,
                          # Medication History
                          allergies, current_medications, fever_treatment_history,
                          # Social History
                          smoking, alcohol, travel_history, living_conditions,
                          # Exposure History
                          contact_with_sick, mosquito_exposure, contaminated_food_water,
                          # Additional Notes
                          additional_notes) -> Tuple[str, str]:
        """
        Process the fever proforma assessment
        
        Returns:
            Tuple of (formatted_output, status_message)
        """
        
        if not self.agent:
            return "Error: API key not configured properly. Please check your .env file.", "❌ Error"
        
        try:
            # Create patient data dictionary
            patient_data = {
                'name': name or 'Not provided',
                'age': age or 'Not provided',
                'gender': gender,
                'date': datetime.now().strftime("%Y-%m-%d"),
                'occupation': occupation or 'Not provided',
                'address': address or 'Not provided',
                'fever_present': fever_present,
                'duration': duration or 'Not provided',
                'onset': onset,
                'fever_frequency': fever_frequency,
                'fever_timing': fever_timing,
                'max_temperature': max_temperature or 'Not provided',
                'chills_shivering': chills_shivering,
                'sweating': sweating,
                'fatigue': fatigue,
                'headache': headache,
                'muscle_pain': muscle_pain,
                'joint_pain': joint_pain,
                'rash': rash,
                'rash_description': rash_description if rash == 'Yes' else '',
                'cough': cough,
                'sputum_present': sputum_present if cough == 'Yes' else '',
                'sore_throat': sore_throat,
                'nasal_discharge': nasal_discharge,
                'abdominal_pain': abdominal_pain,
                'nausea_vomiting': nausea_vomiting,
                'diarrhea': diarrhea,
                'urinary_symptoms': urinary_symptoms,
                'fever_progression': fever_progression,
                'chronic_illnesses': chronic_illnesses or 'None',
                'previous_fever_infections': previous_fever_infections or 'None',
                'allergies': allergies or 'No known allergies',
                'current_medications': current_medications or 'None',
                'fever_treatment_history': fever_treatment_history or 'None',
                'smoking': smoking,
                'alcohol': alcohol,
                'travel_history': travel_history or 'No recent travel',
                'living_conditions': living_conditions or 'Not specified',
                'contact_with_sick': contact_with_sick or 'No',
                'mosquito_exposure': mosquito_exposure or 'No',
                'contaminated_food_water': contaminated_food_water or 'No',
                'additional_notes': additional_notes or 'None'
            }
            
            # Format data for LLM
            formatted_data = self.agent.format_patient_data_for_llm(patient_data)
            
            # Generate diagnosis and next steps
            diagnosis_and_steps = self.agent.generate_diagnosis_and_next_steps(formatted_data)
            
            # Create complete assessment
            final_output = f"""
{formatted_data}

{diagnosis_and_steps}

Assessment completed on: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
"""
            
            # Save to file
            filename = f"fever_assessment_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(final_output)
            
            status_message = f"✅ Assessment completed successfully! Saved to: {filename}"
            
            return final_output, status_message
            
        except Exception as e:
            error_message = f"❌ Error during assessment: {str(e)}"
            return error_message, error_message

def create_gradio_interface():
    """Create and configure the Gradio interface"""
    
    ui = FeverProformaUI()
    
    with gr.Blocks(
        title="Fever Proforma Nurse Agent",
        theme=gr.themes.Soft(),
        css="""
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        .header {
            text-align: center;
            padding: 20px;
            background: linear-gradient(45deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 10px;
            margin-bottom: 20px;
        }
        """
    ) as demo:
        
        # Header
        gr.HTML("""
        <div class="header">
            <h1>🏥 Fever Proforma Nurse Agent</h1>
            <p>AI-powered fever assessment system for healthcare professionals</p>
        </div>
        """)
        
        # API Status
        gr.Markdown(f"**System Status:** {ui.api_status}")
        
        with gr.Tabs():
            # Patient Assessment Tab
            with gr.TabItem("📋 Patient Assessment"):
                with gr.Row():
                    with gr.Column(scale=1):
                        # Patient Information Section
                        gr.Markdown("### 👤 Patient Information")
                        name = gr.Textbox(label="Name", placeholder="Enter patient name")
                        age = gr.Textbox(label="Age", placeholder="Enter age")
                        gender = gr.Radio(["Male", "Female", "Other"], label="Gender", value="Male")
                        occupation = gr.Textbox(label="Occupation", placeholder="Enter occupation")
                        address = gr.Textbox(label="Address", placeholder="Enter address", lines=2)
                        
                        # Chief Complaint Section
                        gr.Markdown("### 🌡️ Chief Complaint")
                        fever_present = gr.Radio(["Yes", "No"], label="Fever Present", value="Yes")
                        duration = gr.Textbox(label="Duration", placeholder="e.g., 3 days")
                        onset = gr.Radio(["Sudden", "Gradual"], label="Onset", value="Gradual")
                        
                        # Fever Characteristics
                        gr.Markdown("### 📊 Fever Characteristics")
                        fever_frequency = gr.Radio(
                            ["Constantly present", "Comes and goes"], 
                            label="Frequency", 
                            value="Comes and goes"
                        )
                        fever_timing = gr.Radio(
                            ["Day", "Night", "Both"], 
                            label="Timing", 
                            value="Both"
                        )
                        max_temperature = gr.Textbox(
                            label="Maximum Temperature", 
                            placeholder="e.g., 102°F or 39°C"
                        )
                    
                    with gr.Column(scale=1):
                        # Associated Symptoms Section
                        gr.Markdown("### 🤒 Associated Symptoms")
                        
                        chills_shivering = gr.Radio(["Yes", "No"], label="Chills and Shivering", value="No")
                        sweating = gr.Radio(["Yes", "No"], label="Sweating", value="No")
                        fatigue = gr.Radio(["Yes", "No"], label="Fatigue", value="No")
                        headache = gr.Radio(["Yes", "No"], label="Headache", value="No")
                        muscle_pain = gr.Radio(["Yes", "No"], label="Muscle Pain", value="No")
                        joint_pain = gr.Radio(["Yes", "No"], label="Joint Pain", value="No")
                        
                        # Rash with conditional description
                        rash = gr.Radio(["Yes", "No"], label="Rash", value="No")
                        rash_description = gr.Textbox(
                            label="Rash Description", 
                            placeholder="Describe the rash if present",
                            visible=False
                        )
                        
                        # Cough with conditional sputum
                        cough = gr.Radio(["Yes", "No"], label="Cough", value="No")
                        sputum_present = gr.Radio(
                            ["Yes", "No"], 
                            label="Sputum Present", 
                            value="No",
                            visible=False
                        )
                        
                        sore_throat = gr.Radio(["Yes", "No"], label="Sore Throat", value="No")
                        nasal_discharge = gr.Radio(["Yes", "No"], label="Nasal Discharge", value="No")
                        abdominal_pain = gr.Radio(["Yes", "No"], label="Abdominal Pain", value="No")
                        nausea_vomiting = gr.Radio(["Yes", "No"], label="Nausea/Vomiting", value="No")
                        diarrhea = gr.Radio(["Yes", "No"], label="Diarrhea", value="No")
                        urinary_symptoms = gr.Radio(["Yes", "No"], label="Urinary Symptoms", value="No")
                        
                        # Fever Progression
                        fever_progression = gr.Radio(
                            ["Improving", "Worsening", "Unchanged"], 
                            label="Fever Progression", 
                            value="Unchanged"
                        )
                
                # Medical History Section
                with gr.Row():
                    with gr.Column():
                        gr.Markdown("### 📋 Medical History")
                        chronic_illnesses = gr.Textbox(
                            label="Chronic Illnesses", 
                            placeholder="e.g., diabetes, hypertension, TB, HIV",
                            lines=2
                        )
                        previous_fever_infections = gr.Textbox(
                            label="Previous Fever/Infections", 
                            placeholder="Previous fever or infection history",
                            lines=2
                        )
                        
                        gr.Markdown("### 💊 Medication History")
                        allergies = gr.Textbox(
                            label="Allergies", 
                            placeholder="List any known allergies"
                        )
                        current_medications = gr.Textbox(
                            label="Current Medications", 
                            placeholder="List current medications",
                            lines=2
                        )
                        fever_treatment_history = gr.Textbox(
                            label="Previous Fever Treatment", 
                            placeholder="e.g., antibiotics, antipyretics",
                            lines=2
                        )
                    
                    with gr.Column():
                        gr.Markdown("### 🚬 Social History")
                        smoking = gr.Radio(["Yes", "No"], label="Smoking", value="No")
                        alcohol = gr.Radio(["Yes", "No"], label="Alcohol", value="No")
                        travel_history = gr.Textbox(
                            label="Travel History (last 6 months)", 
                            placeholder="Recent travel details",
                            lines=2
                        )
                        living_conditions = gr.Textbox(
                            label="Living Conditions", 
                            placeholder="e.g., overcrowding, sanitation",
                            lines=2
                        )
                        
                        gr.Markdown("### 🦠 Exposure History")
                        contact_with_sick = gr.Textbox(
                            label="Contact with Sick Individuals", 
                            placeholder="Recent contact details",
                            lines=2
                        )
                        mosquito_exposure = gr.Textbox(
                            label="Mosquito/Vector Exposure", 
                            placeholder="Mosquito bite or vector exposure details",
                            lines=2
                        )
                        contaminated_food_water = gr.Textbox(
                            label="Contaminated Food/Water Exposure", 
                            placeholder="Food or water contamination details",
                            lines=2
                        )
                
                # Additional Notes
                gr.Markdown("### 📝 Additional Notes")
                additional_notes = gr.Textbox(
                    label="Additional Notes", 
                    placeholder="Any additional observations or notes",
                    lines=3
                )
                
                # Submit Button
                submit_btn = gr.Button("🔍 Generate Assessment", variant="primary", size="lg")
                
                # Status Output
                status_output = gr.Textbox(label="Status", interactive=False)
                
                # Assessment Output
                gr.Markdown("### 📄 Assessment Results")
                assessment_output = gr.Textbox(
                    label="Complete Assessment", 
                    lines=30, 
                    max_lines=50,
                    interactive=False
                )
                
                # Define conditional visibility
                def toggle_rash_description(rash_value):
                    return gr.update(visible=(rash_value == "Yes"))
                
                def toggle_sputum_question(cough_value):
                    return gr.update(visible=(cough_value == "Yes"))
                
                rash.change(toggle_rash_description, rash, rash_description)
                cough.change(toggle_sputum_question, cough, sputum_present)
                
                # Submit button click event
                submit_btn.click(
                    fn=ui.process_assessment,
                    inputs=[
                        name, age, gender, occupation, address,
                        fever_present, duration, onset,
                        fever_frequency, fever_timing, max_temperature,
                        chills_shivering, sweating, fatigue, headache, muscle_pain,
                        joint_pain, rash, rash_description, cough, sputum_present,
                        sore_throat, nasal_discharge, abdominal_pain, nausea_vomiting,
                        diarrhea, urinary_symptoms, fever_progression,
                        chronic_illnesses, previous_fever_infections,
                        allergies, current_medications, fever_treatment_history,
                        smoking, alcohol, travel_history, living_conditions,
                        contact_with_sick, mosquito_exposure, contaminated_food_water,
                        additional_notes
                    ],
                    outputs=[assessment_output, status_output]
                )
            
            # About Tab
            with gr.TabItem("ℹ️ About"):
                gr.Markdown("""
                ## 🏥 Fever Proforma Nurse Agent
                
                This AI-powered system assists healthcare professionals in conducting comprehensive fever assessments based on Indian OPD protocols.
                
                ### ✨ Features:
                - **Comprehensive Data Collection**: Covers all aspects of fever proforma
                - **AI-Powered Analysis**: Uses OpenAI GPT-4 for medical analysis
                - **Indian Healthcare Context**: Considers common fever causes in India
                - **Professional Documentation**: Generates medical-grade reports
                - **Easy to Use Interface**: User-friendly web interface
                
                ### 🩺 Clinical Areas Covered:
                - Patient demographics and chief complaint
                - Detailed fever characteristics and progression
                - Associated symptoms assessment
                - Medical and medication history
                - Social and exposure history
                - Risk factor evaluation
                
                ### ⚠️ Important Disclaimers:
                - This system is designed to **assist** healthcare professionals
                - All diagnoses are **provisional** and require clinical validation
                - Always follow local medical protocols and guidelines
                - Ensure patient privacy and data protection compliance
                
                ### 🔧 Technical Details:
                - Built with Gradio for the web interface
                - Powered by OpenAI GPT-4 for medical analysis
                - Supports comprehensive fever proforma data collection
                - Automatic report generation and saving
                
                ### 📞 Support:
                For technical support or medical questions, please consult with qualified healthcare professionals.
                """)
    
    return demo

def main():
    """Main function to launch the Gradio interface"""
    print("🏥 Starting Fever Proforma Nurse Agent Web Interface...")
    print("=" * 60)
    
    # Create and launch the interface
    demo = create_gradio_interface()
    
    # Launch with configuration
    demo.launch(
        server_name="0.0.0.0",  # Allow external access
        server_port=7860,       # Default Gradio port
        share=False,            # Set to True for public sharing
        debug=True,             # Enable debug mode
        show_error=True,        # Show errors in UI
        quiet=False             # Show startup information
    )

if __name__ == "__main__":
    main()
