import json
from .llmclient import call_llm


# Validation removed per request: we now persist LLM output as-is.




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
    try:
        response_message = call_llm(prompt)
        response_content = response_message.content
        
        # Parse the JSON string
        data = json.loads(response_content)

        # Save LLM-produced data to output without schema validation
        with open(output_path, 'w') as f:
            json.dump(data, f, indent=2)

        print(f"Billing saved to {output_path}")
        return data
        
    except Exception as e:
        print(response_content)
        print(f"Error generating billing data: {e}")
        return None

