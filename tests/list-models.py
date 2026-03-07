import boto3

bedrock = boto3.client('bedrock', region_name='us-east-1')

print("🔍 Listing available Nova models...\n")

try:
    response = bedrock.list_foundation_models()
    
    nova_models = [
        model for model in response['modelSummaries'] 
        if 'nova' in model['modelId'].lower()
    ]
    
    if nova_models:
        print(f"✅ Found {len(nova_models)} Nova models:\n")
        for model in nova_models:
            print(f"Model ID: {model['modelId']}")
            print(f"Name: {model['modelName']}")
            print("-" * 60)
    else:
        print("⚠️  No Nova models found")
        print("\nShowing ALL available models:")
        for model in response['modelSummaries'][:10]:
            print(f"- {model['modelId']}")
        
except Exception as e:
    print(f"❌ Error: {e}")