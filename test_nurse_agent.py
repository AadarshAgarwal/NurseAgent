import unittest
from unittest.mock import patch, MagicMock
import os
import sys
from datetime import datetime

# Add the current directory to the path to import nurse_agent
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from nurse_agent import FeverProformaNurseAgent

class TestFeverProformaNurseAgent(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.test_api_key = "test-api-key-123"
        
    @patch.dict(os.environ, {'API_KEY': 'test-env-api-key'})
    def test_init_with_env_api_key(self):
        """Test initialization with API key from environment variable."""
        agent = FeverProformaNurseAgent()
        self.assertIsNotNone(agent.client)
        
    def test_init_with_provided_api_key(self):
        """Test initialization with provided API key."""
        agent = FeverProformaNurseAgent(self.test_api_key)
        self.assertIsNotNone(agent.client)
        
    @patch.dict(os.environ, {}, clear=True)
    def test_init_without_api_key_raises_error(self):
        """Test that initialization without API key raises ValueError."""
        with self.assertRaises(ValueError) as context:
            FeverProformaNurseAgent()
        self.assertIn("API key not found", str(context.exception))
        
    def test_format_patient_data_for_llm(self):
        """Test patient data formatting for LLM."""
        agent = FeverProformaNurseAgent(self.test_api_key)
        
        # Sample patient data
        patient_data = {
            'name': 'John Doe',
            'age': '35',
            'gender': 'Male',
            'date': '2025-09-21',
            'occupation': 'Teacher',
            'address': 'Mumbai, India',
            'fever_present': 'Yes',
            'duration': '3 days',
            'onset': 'Sudden',
            'fever_frequency': 'Constantly present',
            'fever_timing': 'Both',
            'max_temperature': '102°F',
            'chills_shivering': 'Yes',
            'sweating': 'Yes',
            'fatigue': 'Yes',
            'headache': 'Yes',
            'muscle_pain': 'No',
            'joint_pain': 'No',
            'rash': 'No',
            'cough': 'Yes',
            'sputum_present': 'Yes',
            'sore_throat': 'No',
            'nasal_discharge': 'Yes',
            'abdominal_pain': 'No',
            'nausea_vomiting': 'No',
            'diarrhea': 'No',
            'urinary_symptoms': 'No',
            'fever_progression': 'Worsening',
            'chronic_illnesses': 'None',
            'previous_fever_infections': 'Common cold last year',
            'allergies': 'No known allergies',
            'current_medications': 'None',
            'fever_treatment_history': 'Paracetamol',
            'smoking': 'No',
            'alcohol': 'Occasionally',
            'travel_history': 'No recent travel',
            'living_conditions': 'Good sanitation',
            'contact_with_sick': 'Yes, colleague had flu',
            'mosquito_exposure': 'No',
            'contaminated_food_water': 'No',
            'additional_notes': 'Patient is a school teacher'
        }
        
        formatted_data = agent.format_patient_data_for_llm(patient_data)
        
        # Check that key information is included in formatted data
        self.assertIn('John Doe', formatted_data)
        self.assertIn('35', formatted_data)
        self.assertIn('Male', formatted_data)
        self.assertIn('Teacher', formatted_data)
        self.assertIn('102°F', formatted_data)
        self.assertIn('Constantly present', formatted_data)
        self.assertIn('colleague had flu', formatted_data)
        
    def test_format_patient_data_with_missing_fields(self):
        """Test patient data formatting with missing fields."""
        agent = FeverProformaNurseAgent(self.test_api_key)
        
        # Minimal patient data
        patient_data = {
            'name': 'Jane Smith',
            'age': '28'
        }
        
        formatted_data = agent.format_patient_data_for_llm(patient_data)
        
        # Check that missing fields show "Not provided"
        self.assertIn('Jane Smith', formatted_data)
        self.assertIn('28', formatted_data)
        self.assertIn('Not provided', formatted_data)
        
    @patch('nurse_agent.openai.OpenAI')
    def test_generate_diagnosis_and_next_steps_success(self, mock_openai):
        """Test successful diagnosis generation."""
        # Mock OpenAI response
        mock_response = MagicMock()
        mock_response.choices[0].message.content = """
        PROVISIONAL DIAGNOSIS AND NEXT STEPS:
        
        Based on the patient's presentation, the most likely diagnosis is:
        1. Viral upper respiratory tract infection (Common cold/Flu)
        
        NEXT STEPS:
        1. Symptomatic treatment with paracetamol
        2. Rest and hydration
        3. Follow-up if symptoms worsen
        """
        
        mock_client = MagicMock()
        mock_client.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_client
        
        agent = FeverProformaNurseAgent(self.test_api_key)
        result = agent.generate_diagnosis_and_next_steps("Test patient data")
        
        self.assertIn("PROVISIONAL DIAGNOSIS", result)
        self.assertIn("Viral upper respiratory", result)
        self.assertIn("paracetamol", result)
        
    @patch('nurse_agent.openai.OpenAI')
    def test_generate_diagnosis_and_next_steps_api_error(self, mock_openai):
        """Test diagnosis generation with API error."""
        # Mock OpenAI client to raise an exception
        mock_client = MagicMock()
        mock_client.chat.completions.create.side_effect = Exception("API Error")
        mock_openai.return_value = mock_client
        
        agent = FeverProformaNurseAgent(self.test_api_key)
        result = agent.generate_diagnosis_and_next_steps("Test patient data")
        
        self.assertIn("Error generating diagnosis", result)
        self.assertIn("API Error", result)
        
    @patch('builtins.input')
    @patch('nurse_agent.openai.OpenAI')
    def test_collect_patient_data(self, mock_openai, mock_input):
        """Test patient data collection with mocked inputs."""
        # Mock user inputs
        mock_input.side_effect = [
            'Test Patient',      # name
            '30',               # age
            'Female',           # gender
            '2025-09-21',      # date
            'Engineer',         # occupation
            'Delhi, India',     # address
            'Yes',              # fever_present
            '2 days',           # duration
            'Gradual',          # onset
            'Comes and goes',   # fever_frequency
            'Night',            # fever_timing
            '101°F',            # max_temperature
            'Yes',              # chills_shivering
            'Yes',              # sweating
            'Yes',              # fatigue
            'Yes',              # headache
            'No',               # muscle_pain
            'No',               # joint_pain
            'No',               # rash
            'No',               # cough
            'No',               # sore_throat
            'No',               # nasal_discharge
            'No',               # abdominal_pain
            'No',               # nausea_vomiting
            'No',               # diarrhea
            'No',               # urinary_symptoms
            'Improving',        # fever_progression
            'None',             # chronic_illnesses
            'None',             # previous_fever_infections
            'No',               # allergies
            'None',             # current_medications
            'Paracetamol',      # fever_treatment_history
            'No',               # smoking
            'No',               # alcohol
            'No',               # travel_history
            'Good',             # living_conditions
            'No',               # contact_with_sick
            'No',               # mosquito_exposure
            'No',               # contaminated_food_water
            'None'              # additional_notes
        ]
        
        agent = FeverProformaNurseAgent(self.test_api_key)
        patient_data = agent.collect_patient_data()
        
        # Verify collected data
        self.assertEqual(patient_data['name'], 'Test Patient')
        self.assertEqual(patient_data['age'], '30')
        self.assertEqual(patient_data['gender'], 'Female')
        self.assertEqual(patient_data['occupation'], 'Engineer')
        self.assertEqual(patient_data['fever_present'], 'Yes')
        self.assertEqual(patient_data['duration'], '2 days')
        self.assertEqual(patient_data['fever_progression'], 'Improving')
        
    @patch('builtins.input')
    @patch('nurse_agent.openai.OpenAI')
    def test_run_assessment_integration(self, mock_openai, mock_input):
        """Test complete assessment workflow integration."""
        # Mock user inputs (minimal set)
        mock_input.side_effect = [
            'Integration Test Patient',  # name
            '25',                       # age
            'Male',                     # gender
            '',                         # date (will use current date)
            'Software Developer',       # occupation
            'Bangalore, India',         # address
            'Yes',                      # fever_present
            '1 day',                    # duration
            'Sudden',                   # onset
            'Constantly present',       # fever_frequency
            'Both',                     # fever_timing
            '100°F',                    # max_temperature
        ] + ['No'] * 20 + [          # All symptoms as No
            'Improving',                # fever_progression
            'None',                     # chronic_illnesses
            'None',                     # previous_fever_infections
            'No',                       # allergies
            'None',                     # current_medications
            'None',                     # fever_treatment_history
            'No',                       # smoking
            'No',                       # alcohol
            'No',                       # travel_history
            'Good',                     # living_conditions
            'No',                       # contact_with_sick
            'No',                       # mosquito_exposure
            'No',                       # contaminated_food_water
            'Mild fever, no other symptoms'  # additional_notes
        ]
        
        # Mock OpenAI response
        mock_response = MagicMock()
        mock_response.choices[0].message.content = """
        PROVISIONAL DIAGNOSIS AND NEXT STEPS:
        
        Based on the patient's presentation:
        1. Mild viral infection
        
        NEXT STEPS:
        1. Monitor symptoms
        2. Symptomatic treatment
        """
        
        mock_client = MagicMock()
        mock_client.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_client
        
        agent = FeverProformaNurseAgent(self.test_api_key)
        result = agent.run_assessment()
        
        # Verify the complete assessment includes all sections
        self.assertIn('Integration Test Patient', result)
        self.assertIn('Software Developer', result)
        self.assertIn('PROVISIONAL DIAGNOSIS', result)
        self.assertIn('Mild viral infection', result)
        self.assertIn('Assessment completed on:', result)


class TestNurseAgentUtilities(unittest.TestCase):
    """Test utility functions and edge cases."""
    
    def test_patient_data_with_special_characters(self):
        """Test handling of special characters in patient data."""
        agent = FeverProformaNurseAgent("test-key")
        
        patient_data = {
            'name': 'José María García',
            'address': '123 Main St., Apt #4B',
            'additional_notes': 'Patient says: "I feel terrible!" & other symptoms...'
        }
        
        formatted_data = agent.format_patient_data_for_llm(patient_data)
        
        # Should handle special characters without errors
        self.assertIn('José María García', formatted_data)
        self.assertIn('Apt #4B', formatted_data)
        self.assertIn('I feel terrible!', formatted_data)
        
    def test_empty_patient_data(self):
        """Test formatting with completely empty patient data."""
        agent = FeverProformaNurseAgent("test-key")
        
        patient_data = {}
        formatted_data = agent.format_patient_data_for_llm(patient_data)
        
        # Should handle empty data gracefully
        self.assertIn('Not provided', formatted_data)
        self.assertIn('None provided', formatted_data)


def create_sample_test_data():
    """Helper function to create sample test data for manual testing."""
    return {
        'name': 'Test Patient',
        'age': '45',
        'gender': 'Female',
        'date': datetime.now().strftime("%Y-%m-%d"),
        'occupation': 'Nurse',
        'address': 'Mumbai, Maharashtra',
        'fever_present': 'Yes',
        'duration': '4 days',
        'onset': 'Gradual',
        'fever_frequency': 'Comes and goes',
        'fever_timing': 'Night',
        'max_temperature': '103°F',
        'chills_shivering': 'Yes',
        'sweating': 'Yes',
        'fatigue': 'Yes',
        'headache': 'Yes',
        'muscle_pain': 'Yes',
        'joint_pain': 'No',
        'rash': 'No',
        'cough': 'Yes',
        'sputum_present': 'No',
        'sore_throat': 'Yes',
        'nasal_discharge': 'No',
        'abdominal_pain': 'No',
        'nausea_vomiting': 'No',
        'diarrhea': 'No',
        'urinary_symptoms': 'No',
        'fever_progression': 'Worsening',
        'chronic_illnesses': 'Hypertension',
        'previous_fever_infections': 'Dengue 2 years ago',
        'allergies': 'Penicillin allergy',
        'current_medications': 'Amlodipine 5mg daily',
        'fever_treatment_history': 'Paracetamol, Ibuprofen',
        'smoking': 'No',
        'alcohol': 'Occasionally',
        'travel_history': 'Visited rural area 1 week ago',
        'living_conditions': 'Urban area, good sanitation',
        'contact_with_sick': 'Yes, treated fever patients at work',
        'mosquito_exposure': 'Yes, many mosquitoes in rural area visited',
        'contaminated_food_water': 'Ate street food during travel',
        'additional_notes': 'Healthcare worker with recent rural exposure and high fever'
    }


if __name__ == '__main__':
    # Set up test environment
    print("Running Fever Proforma Nurse Agent Tests...")
    print("=" * 50)
    
    # Create test suite
    suite = unittest.TestLoader().loadTestsFromModule(sys.modules[__name__])
    
    # Run tests with verbose output
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "=" * 50)
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.failures:
        print("\nFAILURES:")
        for test, traceback in result.failures:
            print(f"- {test}: {traceback}")
    
    if result.errors:
        print("\nERRORS:")
        for test, traceback in result.errors:
            print(f"- {test}: {traceback}")
    
    # Exit with appropriate code
    sys.exit(0 if result.wasSuccessful() else 1)
