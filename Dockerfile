# Imagem oficial do Python
FROM python:3.11-slim

# Define o diretório de trabalho dentro do container
WORKDIR /app

# Copia todos os arquivos do projeto
COPY . /app

# Instala apenas o Flask
RUN pip install --no-cache-dir Flask

# Expõe a porta que o Flask vai usar
EXPOSE 5000

# Comando para rodar o Flask
CMD ["python", "app.py"]
