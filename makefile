# Define the image name and tag
IMAGE_NAME = rag-spark:latest

.PHONY: build

# The command to run the docker build
build:
	docker build -t $(IMAGE_NAME) .



