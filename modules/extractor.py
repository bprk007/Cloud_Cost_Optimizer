import json
from typing import List, Optional
from pydantic import BaseModel, ValidationError
from .llmclient import call_llm

#JSON schema for project profile validation
class ProjectProfile(BaseModel):
    name: str
    budget_inr_per_month: Optional[float] = None
    description: str
    tech_stack: dict[str, Optional[str]]
    non_functional_requirements: List[str]

def extract_project_profile(description_path: str, output_path: str):
    """
    Reads the project description, calls the LLM to extract the profile, validates against the schema,
    and saves the result to a JSON file.
    """
    try:
        with open(description_path, 'r') as f:
            description = f.read()
    except FileNotFoundError:
        print(f"Error: Description file not found at {description_path}")
        return

    prompt = [
    {
        "role": "system",
        "content": (
            "You are a strict JSON generator that converts a Product Requirements Document (PRD) "
            "written in plain English into a structured JSON specification.\n\n"

            "RULES:\n"
            "- Output ONLY valid JSON.\n"
            "- Do NOT include markdown, comments, explanations, or extra text.\n"
            "- The output MUST conform to the schema structure.\n"
            "- Use concise, concrete language.\n"
            "- Infer reasonable technical choices when implied by the PRD.\n"
            "- If a value cannot be inferred, use null.\n"
            "- Do not invent features or components not implied by the PRD.\n\n"

            "SCHEMA:\n"
            "{\n"
            '  "name": string,\n'
            '  "budget_inr_per_month": number | null,\n'
            '  "description": string,\n'
            '  "tech_stack": {\n'
            '    "<component_name>": string | null\n'
            "  },\n"
            '  "non_functional_requirements": string[]\n'
            "}\n\n"

            "SCHEMA RULES:\n"
            "- tech_stack is a flexible object.\n"
            "- Include ONLY the components explicitly mentioned or clearly implied in the PRD.\n"
            "- Do NOT force predefined keys like frontend, backend, hosting, etc.\n"
            "- Component names must be lowercase snake_case (e.g., frontend, backend, database, monitoring, cache).\n"
            "- If a component is implied but the specific technology is unclear, set its value to null.\n"
            "- If a component is not mentioned or implied, omit it entirely from tech_stack.\n\n"

            "FIELD GUIDELINES:\n"
            "- name: Short product name (2–5 words).\n"
            "- budget_inr_per_month: Estimated monthly infra + tooling cost, or null if unclear.\n"
            "- description: 1–2 sentence summary of what the product does.\n"
            "- tech_stack: Production-ready technologies where possible, without forcing categories.\n"
            "- non_functional_requirements: Clear, testable requirements (e.g., 'Low latency', 'Audit logging')."
        ),
    },
    {
        "role": "user",
        "content": description,
    },
]



    print("Extracting project profile...")
    max_retries = 3
    
    for attempt in range(1, max_retries + 1):
        try:
            if attempt > 1:
                print(f"Retry attempt {attempt}/{max_retries}...")
            
            response_message = call_llm(prompt)
            response_content = response_message.content
            
            # Parse the JSON string
            data = json.loads(response_content)

            # JSON Schema validation with Pydantic
            try:
                profile = ProjectProfile(**data)
                validated_data = profile.model_dump()
            except ValidationError as ve:
                print(f"Schema Validation Error (attempt {attempt}/{max_retries}): {ve}")
                if attempt < max_retries:
                    continue
                return None

            with open(output_path, 'w') as f:
                json.dump(validated_data, f, indent=2)
                
            print(f"Profile saved to {output_path}")
            return validated_data
            
        except json.JSONDecodeError as je:
            print(f"JSON parsing error (attempt {attempt}/{max_retries}): {je}")
            if attempt < max_retries:
                continue
            return None
        except Exception as e:
            print(f"Error extracting profile (attempt {attempt}/{max_retries}): {e}")
            if attempt < max_retries:
                continue
            return None
    
    return None


