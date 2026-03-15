import boto3
import json

bedrock_runtime = boto3.client('bedrock-runtime', region_name='us-east-1')

print("🧪 Testing Nova 2 Lite from India...\n")

try:
    response = bedrock_runtime.invoke_model(
        modelId='us.amazon.nova-2-lite-v1:0',  # ← Use Nova Lite (not Nova 2 Lite)
        body=json.dumps({
            "messages": [
                {
                    "role": "user",
                    "content": [{"text": "Hello! Confirm you're working."}]
                }
            ],
            "inferenceConfig": {
                "max_new_tokens": 50,
                "temperature": 0.7
            }
        })
    )
    
    result = json.loads(response['body'].read())
    answer = result['output']['message']['content'][0]['text']
    
    print("✅ SUCCESS! Nova Lite is working from India!\n")
    print(f"Response: {answer}\n")
    print("🎉 You're ready to build MaxApply!")
    print(f"💰 Cost: ~$0.001\n")
    
except Exception as e:
    print(f"❌ Error: {e}")