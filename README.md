# Cloud Cost Optimizer

An AI-powered CLI tool that analyzes cloud infrastructure descriptions and generates cost optimization recommendations with detailed reports and interactive HTML visualizations.

## Features

- **Project Profile Extraction**: Parse project descriptions using AI to extract infrastructure details
- **Mock Billing Simulation**: Generate realistic billing data for multiple cloud providers (Azure, GCP, or general cloud)
- **Cost Analysis**: Analyze billing patterns and identify optimization opportunities
- **HTML Recommendations**: View recommendations in a styled, interactive HTML dashboard
- **Multi-Provider Support**: Support for Azure, Google Cloud Platform (GCP), and provider-agnostic recommendations

## Project Structure

```
CloudCostOptimizer/
├── main.py                    # Main CLI application
├── requirements.txt           # Python dependencies
├── README.md                  # This file
├── modules/
│   ├── __init__.py
│   ├── extractor.py          # AI-powered profile extraction
│   ├── billing.py            # Billing simulation engine
│   ├── analyzer.py           # Cost analysis logic
│   ├── llmclient.py          # OpenAI API client
│   └── html_exporter.py      # HTML report generation
└── data/
    ├── project_description.txt          # User input (generated)
    ├── project_profile.json             # Extracted infrastructure profile
    ├── mock_billing.json                # Simulated billing data
    ├── cost_optimization_report.json    # Analysis results
    └── recommendations.html             # Interactive HTML dashboard
```

## Installation

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- HuggingFace API Key (put it in .env file in the root folder)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/bprk007/Cloud_Cost_Optimizer.git
   cd CloudCostOptimizer
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   
   Create a `.env` file in the project root:
   ```
   HF_API_KEY="your_hf_api_key_here"
   ```
   
   Alternatively, set the environment variable directly:
   ```bash
   export HF_API_KEY=your_hf_api_key_here
   ```

## Usage

### Running the Application

Start the interactive CLI:

```bash
python main.py
```

You'll see the main menu:

```
=========================================
      AI Cloud Cost Optimizer CLI        
=========================================
1. Enter New Project Description
2. Run Complete Cost Analysis
3. View Recommendations
4. Export Report
5. Exit

Select an option (1-5):
```

### Step-by-Step Workflow

#### Step 1: Enter Project Description

Select option `1` to provide your cloud infrastructure description:

```
--- 1. Enter New Project Description ---
Type your project description below. Press Ctrl+Z/Ctrl+D to finish:
```

**Example description:**
```
We are building a food delivery application with the following architecture:
- Frontend: React-based web and mobile app
- Backend: Node.js microservices running on VMs
- Database: PostgreSQL for relational data
- Storage: Blob storage for images and documents
- Load Balancing: Azure Load Balancer for traffic distribution
- Monitoring: Application Insights for observability
- Search: Cognitive Search for restaurant/food item search
- Authentication: Azure Active Directory integration

Expected monthly traffic: 1M requests
Peak concurrent users: 10,000
Data storage: 500GB initially, growing 10% monthly
```

#### Step 2: Run Complete Cost Analysis

Select option `2` to analyze the infrastructure:

```
--- 2. Running Complete Cost Analysis ---
```

The tool will:
1. Extract infrastructure profile from your description
2. Ask you to select a cloud provider:
   ```
   Select Cloud Provider for Billing Simulation:
   1. Azure
   2. GCP
   3. General / Agnostic
   Select (1-3) [Default: 3]:
   ```
3. Generate mock billing data
4. Perform cost analysis
5. Create optimization recommendations

#### Step 3: View Recommendations

Select option `3` to generate an interactive HTML dashboard:

```
--- 3. View Recommendations (HTML) ---
HTML recommendations page generated at: /path/to/data/recommendations.html
Open this file in your browser to view.
```

The generated HTML includes:
- **Summary Cards**: Total monthly cost, budget, and budget variance
- **Recommendation Cards**: 
  - Service being optimized
  - Recommendation type (cost reduction, optimization, etc.)
  - Potential savings in INR
  - Cloud providers affected
  - Implementation details

#### Step 4: Export Report

Select option `4` to export the analysis:

```
--- 4. Export Report ---
Report is available at: /path/to/data/cost_optimization_report.json
You can copy this individual file or view it directly.
```

## Output Files

All outputs are saved to the `data/` directory:

| File | Purpose |
|------|---------|
| `project_description.txt` | Original infrastructure description |
| `project_profile.json` | Extracted infrastructure components |
| `mock_billing.json` | Simulated monthly billing data |
| `cost_optimization_report.json` | Analysis results and recommendations |
| `recommendations.html` | Interactive HTML dashboard |

## Example Workflow

Here's a complete example session:

```bash
# Start the application
python main.py

# Output:
# =========================================
#       AI Cloud Cost Optimizer CLI        
# =========================================
# 1. Enter New Project Description
# 2. Run Complete Cost Analysis
# 3. View Recommendations
# 4. Export Report
# 5. Exit
# 
# Select an option (1-5): 1

# --- 1. Enter New Project Description ---
# Type your project description below. Press Ctrl+Z/Ctrl+D to finish:
# (Enter your description and press Ctrl+D on Linux/Mac or Ctrl+Z + Enter on Windows)

# Description saved to /home/user/CloudCostOptimizer/data/project_description.txt
# Description saved ready for analysis.
# 
# Press Enter to continue...

# Select an option (1-5): 2

# --- 2. Running Complete Cost Analysis ---
# Select Cloud Provider for Billing Simulation:
# 1. Azure
# 2. GCP
# 3. General / Agnostic
# Select (1-3) [Default: 3]: 1

# Analysis Complete. Report generated.
# 
# Press Enter to continue...

# Select an option (1-5): 3

# --- 3. View Recommendations (HTML) ---
# HTML recommendations page generated at: /home/user/CloudCostOptimizer/data/recommendations.html
# Open this file in your browser to view.
# 
# Press Enter to continue...

# Select an option (1-5): 5
# Exiting...
```

## Dependencies

- **openai** (>=1.0.0): OpenAI API client for AI-powered analysis
- **python-dotenv** (>=1.0.0): Environment variable management

Install all dependencies with:
```bash
pip install -r requirements.txt
```

## Tools Used

- **Gemini**: Used for research purposes during the development of this project, including best practices for cloud cost optimization, prompt engineering techniques, and architectural guidance.

