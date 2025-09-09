FROM dart:stable


WORKDIR /app


COPY app.py .


RUN apt-get update && \
    apt-get install -y python3 python3-pip && \
    pip3 install --break-system-packages flask && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*


EXPOSE 5000


CMD ["python3", "app.py"]


