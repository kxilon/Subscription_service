FROM python:3.11-alpine

COPY requirements.txt /temp/requirements.txt
COPY . /telegram_bot
WORKDIR /telegram_bot
EXPOSE 8001

RUN apk add --no-cache gcc musl-dev libffi-dev openssl-dev

RUN pip install -r /temp/requirements.txt

RUN adduser --disabled-password bot-user

USER bot-user


CMD ["python", "bot.py"]