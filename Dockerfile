#FROM node:22
#workdir PythonProject3
#copy Visualization.py .
#CMD ["node", ".py"]
#
#
#
#FROM python:3.11
#
#WORKDIR /app
#
#COPY . .
#
#RUN pip install --no-cache-dir -r requirements.txt
#
#CMD ["python", "Visualization.py"]

FROM python:3.11

WORKDIR /app

COPY .. .

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 5000

CMD ["python", "app.py"]