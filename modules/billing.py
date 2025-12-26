import json
from typing import List, Optional
from pydantic import BaseModel, ValidationError, Field
from .llmclient import call_llm


# Pydantic schema for billing record validation
class BillingRecord(BaseModel):
    month: str
    service: Optional[str]
    resource_id: Optional[str]
    region: Optional[str]
    usage_type: Optional[str]
    usage_quantity: float = Field(ge=0)  # Must be non-negative
    unit: Optional[str]
    cost_inr: float = Field(ge=0)  # Must be non-negative
    desc: Optional[str]

class BillingData(BaseModel):
    billing_data: List[BillingRecord]


def generate_mock_billing(profile_path: str, output_path: str, provider: str = "General Cloud"):
    """
    Generates synthetic billing data based on the project profile.
    """
    try:
        with open(profile_path, 'r') as f:
            profile = json.load(f)
    except FileNotFoundError:
        print(f"Error: Profile file not found at {profile_path}")
        return

    prompt=[
        {
            "role": "system",
            "content": (
                "You are a cloud billing simulator.\n"
                "Generate realistic, synthetic monthly cloud billing data.\n\n"
                "Rules:\n"
                "- Output ONLY valid JSON (no markdown, no explanation)\n"
                "- Output an array of 12–20 records\n"
                "- Distribute costs across compute, database, storage, networking, monitoring, etc\n"
                f"- target provider: {provider}\n"
                "- Use realistic regions, usage units, and descriptions specific to the provider if applicable\n\n"
                "Each record MUST contain:\n"
                "month, service, resource_id, region, usage_type,\n"
                "usage_quantity, unit, cost_inr, desc"
            ),
        },
        {
            "role": "user",
            "content": (
                "Project profile:\n"
                f"{json.dumps(profile, indent=2)}\n\n"
                f"Generate mock billing data for one month for {provider}."
            ),
        },
    ]

    print("Generating synthetic billing data...")
    max_retries = 3
    
    for attempt in range(1, max_retries + 1):
        try:
            if attempt > 1:
                print(f"Retry attempt {attempt}/{max_retries}...")
            
            response_message = call_llm(prompt)
            response_content = response_message.content
            
            # Parse the JSON string
            data = json.loads(response_content)

            # Validate with Pydantic schema
            try:
                billing = BillingData(**data)
                validated_data = billing.model_dump()
            except ValidationError as ve:
                print(f"\n❌ Schema Validation Failed (attempt {attempt}/{max_retries})")
                print("=" * 60)
                
                # Extract detailed error information
                errors = ve.errors()
                missing_fields = []
                type_errors = []
                value_errors = []
                
                for error in errors:
                    field_path = " → ".join(str(loc) for loc in error['loc'])
                    error_type = error['type']
                    error_msg = error['msg']
                    
                    if 'missing' in error_type:
                        missing_fields.append(f"  • {field_path}")
                    elif 'type_error' in error_type or error_type in ['float_parsing', 'int_parsing', 'string_type']:
                        type_errors.append(f"  • {field_path}: {error_msg}")
                    else:
                        value_errors.append(f"  • {field_path}: {error_msg}")
                
                if missing_fields:
                    print("\n⚠️  Missing Required Fields:")
                    print("\n".join(missing_fields))
                
                if type_errors:
                    print("\n⚠️  Type Errors:")
                    print("\n".join(type_errors))
                
                if value_errors:
                    print("\n⚠️  Value Validation Errors:")
                    print("\n".join(value_errors))
                
                print("\n📋 Expected Schema:")
                print("  {")
                print('    "billing_data": [')
                print("      {")
                print('        "month": "YYYY-MM" (string),')
                print('        "service": "Service Name" (string),')
                print('        "resource_id": "resource-id" (string),')
                print('        "region": "region-name" (string),')
                print('        "usage_type": "TYPE" (string),')
                print('        "usage_quantity": 0.0 (number >= 0),')
                print('        "unit": "UNIT" (string),')
                print('        "cost_inr": 0.0 (number >= 0),')
                print('        "desc": "Description" (string)')
                print("      }")
                print("    ]")
                print("  }")
                print("=" * 60)
                
                if attempt < max_retries:
                    continue
                return None
            
            # Save to output file
            with open(output_path, 'w') as f:
                json.dump(validated_data, f, indent=2)
                
            print(f"Billing saved to {output_path}")
            return validated_data
            
        except json.JSONDecodeError as je:
            print(f"JSON parsing error (attempt {attempt}/{max_retries}): {je}")
            if attempt < max_retries:
                continue
            return None
        except Exception as e:
            print(f"Error generating billing data (attempt {attempt}/{max_retries}): {e}")
            if attempt < max_retries:
                continue
            return None
    
    return None
