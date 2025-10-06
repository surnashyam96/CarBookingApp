import json

# import requests


def lambda_handler(event, context):
    input = event
    print('some files have been updated')
    print(event)

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "hello world",
            # "location": ip.text.replace("\n", "")
        }),
    }
