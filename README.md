# MLops_Visa

MLOPs Tool: https://www.evidentlyai.com/
MongoDB: https://account.mongodb.com/account/login
Data link: https://www.kaggle.com/datasets/moro23/easyvisa-dataset

## Git commands

```bash
git add .

git commit -m "Updated"

git push origin main
```


## How to run?

```bash
conda create -n visa python=3.8 -y
```

```bash
conda activate visa
```

```bash
pip install -r requirements.txt
```


## workflow

1.constants
2.entity
3.components
4.pipeline
5.Main file




## Configure secrets (.env)

Credentials are **never** hardcoded in the code or notebooks. They are read from environment
variables, which are loaded automatically from a local `.env` file (ignored by git and docker).

```bash
cp .env.example .env
# then edit .env and fill in MONGODB_URL, AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, TRAIN_API_TOKEN
```

| Variable | Purpose |
|---|---|
| `MONGODB_URL` | MongoDB Atlas connection string |
| `AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY` | Access to the S3 model registry |
| `AWS_DEFAULT_REGION` | AWS region (default `us-east-1`) |
| `TRAIN_API_TOKEN` | Required to call `/train` (send it as the `X-Train-Token` header or `?token=`) |

Real environment variables (Docker, CI) take precedence over `.env`.

## CI/CD secrets

Add these as GitHub repository secrets: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`,
`AWS_DEFAULT_REGION`, `ECR_REPO`, `MONGODB_URL`, `TRAIN_API_TOKEN`.