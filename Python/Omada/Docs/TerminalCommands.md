# Terminal Commands

[Back](index.md)

```bash
cd src
docker system prune

docker image build -t omada-app .
docker compose create
docker run omada-app

docker ps -a
docker images
docker container ls

# Obsolete
docker run -p 5000:5000 -v "./cfg:/config" -d omada-app
```
