FROM python:3.9-alpine3.16

COPY requirements.txt /temp/requirements.txt
COPY django /django
WORKDIR /django
EXPOSE 8000

RUN apk add --no-cache build-base postgresql13-dev postgresql13-client

RUN pip install -r /temp/requirements.txt

RUN adduser --disabled-password service-user

USER service-user