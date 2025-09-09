FROM python:3.12-alpine


WORKDIR /app


COPY app.py .


RUN pip install flask requests


EXPOSE 8080


CMD [ "python3", "app.py"]