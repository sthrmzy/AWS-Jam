import os
import boto3

s3 = boto3.client("s3")

def lambda_handler(event, context):
    try:
        # Obtém o conteúdo secreto do S3
        secret_content = (
            s3.get_object(
                Bucket=os.getenv("S3_BUCKET"),
                Key=os.getenv("S3_OBJECT_KEY")
            )["Body"]
            .read()
            .decode("utf-8")
        )

        # Retorno no formato esperado pelo API Gateway
        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "text/plain"
            },
            "body": secret_content
        }

    except Exception as e:
        # Caso aconteça algum erro, retorne detalhes
        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": str(e)
        }
