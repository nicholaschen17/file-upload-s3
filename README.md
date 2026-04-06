# File upload to S3

A small Python web app that uploads files to Amazon S3. The server is built with [Flask](https://flask.palletsprojects.com/), talks to AWS using the official SDK via [boto3](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html), and serves a minimal UI with plain HTML and CSS.

## What it does

- Presents a simple form in the browser to choose a file and submit it.
- Receives the upload in Flask, then uses boto3 to put the object into a configured S3 bucket.
- Keeps the front end lightweight: semantic HTML for structure and a small stylesheet for layout and readability.

## Stack

| Layer | Technology |
| --- | --- |
| Runtime | Python 3 |
| Web framework | Flask |
| AWS | boto3 (S3 client) |
| UI | HTML templates + CSS |

## Prerequisites

- Python 3.10+ (or another supported 3.x version you prefer)
- An AWS account, an S3 bucket, and IAM credentials that allow `s3:PutObject` (and any other operations you need) on that bucket
- AWS credentials available to boto3 (for example environment variables, `~/.aws/credentials`, or an IAM role if you deploy on AWS)

## Configuration

Set the bucket name (and region if required) in a way your Flask app can read—commonly environment variables such as `AWS_S3_BUCKET` and `AWS_REGION`. Do not commit secrets or `.env` files; this repository’s `.gitignore` already excludes `.env`.

## Running locally

Install dependencies (at minimum `flask` and `boto3`), export the variables your app expects, then start the Flask development server—for example:

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install flask boto3
export AWS_S3_BUCKET=your-bucket-name
# Ensure AWS credentials are configured (e.g. aws configure or env vars)
flask run
```

Adjust the command to match how your application entrypoint is defined once the code is in place.

## License

See [LICENSE](LICENSE) in this repository.


## .env

Can be set at the root level of the directory or in /file-upload-site with the following variables

```
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_REGION=
AWS_S3_BUCKET=
ADMIN_PASSWORD=
SECRET_KEY=
```