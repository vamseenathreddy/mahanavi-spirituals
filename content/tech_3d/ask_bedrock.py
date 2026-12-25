import boto3

bedrock = boto3.client("bedrock-runtime")

reply = bedrock.converse(
    modelId="YOUR-MODEL-ID",  # copy one from the model list
    messages=[{
        "role": "user",
        "content": [{"text": "Write a welcome line for my candle shop"}],
    }],
)

print(reply["output"]["message"]["content"][0]["text"])
