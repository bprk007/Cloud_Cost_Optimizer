import os
import sys
import json
from modules.extractor import extract_project_profile
from modules.billing import generate_mock_billing
from modules.analyzer import analyze_costs
from modules.html_exporter import createHTML

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
DESCRIPTION_FILE = os.path.join(DATA_DIR, 'project_description.txt')
PROFILE_FILE = os.path.join(DATA_DIR, 'project_profile.json')
BILLING_FILE = os.path.join(DATA_DIR, 'mock_billing.json')
REPORT_FILE = os.path.join(DATA_DIR, 'cost_optimization_report.json')
RECOMMENDATIONS_HTML = os.path.join(DATA_DIR, 'recommendations.html')


def print_header():
    print("=========================================")
    print("      AI Cloud Cost Optimizer CLI        ")
    print("=========================================")

#creating data directory if it doesn't exist
def ensure_data_dir():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)


# --- Feature Functions ---

def input_description():
    ensure_data_dir()
    print("\n--- 1. Enter New Project Description ---")
    print("Type your project description below. Press Ctrl+Z/Ctrl+D to finish:")
    #read and save project description from stdin
    try:
        lines = sys.stdin.read()
        if lines.strip():
            with open(DESCRIPTION_FILE, 'w') as f:
                f.write(lines)
            print(f"\nDescription saved to {DESCRIPTION_FILE}")
            
           
            print("Description saved ready for analysis.")
        else:
            print("\nNo input provided.")
    except Exception as e:
        print(f"\nError saving description: {e}")

def run_analysis():
    # Ensure data directory exists
    ensure_data_dir()
    print("\n--- 2. Running Complete Cost Analysis ---")
    
    if not os.path.exists(DESCRIPTION_FILE):
        print(f"Error: {DESCRIPTION_FILE} not found. Please enter a description first.")
        return False

    # Step 1: Extract Profile
    if not extract_project_profile(DESCRIPTION_FILE, PROFILE_FILE):
        print("Profile extraction failed.")
        return False

    # Step 2: Generate Billing
    # We can ask for provider here or default to General.
    print("\nSelect Cloud Provider for Billing Simulation:")
    print("1. Azure")
    print("2. GCP")
    print("3. General / Agnostic")
    p_choice = input("Select (1-3) [Default: 3]: ").strip()
    
    provider_map = {'1': 'Azure', '2': 'Google Cloud Platform (GCP)', '3': 'General Cloud'}
    provider = provider_map.get(p_choice, 'General Cloud')
    if not generate_mock_billing(PROFILE_FILE, BILLING_FILE, provider=provider):
        print("Billing generation failed.")
        return False

    # Step 3: Analyze and generate report
    if not analyze_costs(PROFILE_FILE, BILLING_FILE, REPORT_FILE):
        print("Analysis failed.")
        return False

    print("\nAnalysis Complete. Report generated.")
    return True

def view_recommendations():
        #This function generates the HTML recommendations page
        print("\n--- 3. View Recommendations (HTML) ---")
        if not os.path.exists(REPORT_FILE):
                print("No report found. Please run the analysis first.")
                return

        try:
                ensure_data_dir()
                output_path = createHTML(REPORT_FILE, RECOMMENDATIONS_HTML)
                print(f"HTML recommendations page generated at: {output_path}")
                print("Open this file in your browser to view.")
        except Exception as e:
                print(f"Error generating HTML: {e}")

def export_report():
    print("\n--- 4. Export Report ---")
    if not os.path.exists(REPORT_FILE):
        print("No report found to export.")
        return
    
    print(f"Report is available at: {REPORT_FILE}")
    print("You can copy this individual file or view it directly.")

def main():
    while True:
        # clear_screen() 
        print_header()
        print("1. Enter New Project Description")
        print("2. Run Complete Cost Analysis")
        print("3. View Recommendations")
        print("4. Export Report")
        print("5. Exit")
        
        choice = input("\nSelect an option (1-5): ")
        
        if choice == '1':
            input_description()
        elif choice == '2':
            run_analysis()
        elif choice == '3':
            view_recommendations()
        elif choice == '4':
            export_report()
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid option. Please try again.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
