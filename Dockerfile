# -------------------------------
#  STAGE: Base
# -------------------------------
FROM python:3.12-alpine as base

ARG USER_ID=1000
ARG USER_NAME="application"
ARG GROUP_ID=1000
ARG GROUP_NAME="service"
ARG WORKDIR_PATH="/home/application/app"

ENV WORKDIR_PATH="${WORKDIR_PATH}"
ENV PATH="${WORKDIR_PATH}/python_env/bin:${PATH}"
ENV PYTHONPATH="${WORKDIR_PATH}/src:${PYTHONPATH}"
ENV APP_NAME="AVW-ADMIN"

RUN apk update && \
  apk upgrade --no-cache && \
  apk add --no-cache \
  openssl \
  libssl3 \
  libcrypto3 \
  ca-certificates

# Cria grupo e usuário
RUN addgroup -g ${GROUP_ID} ${GROUP_NAME} && \
  adduser -D -u ${USER_ID} -G ${GROUP_NAME} ${USER_NAME} && \
  mkdir -p ${WORKDIR_PATH} && \
  chown -R ${USER_NAME}:${GROUP_NAME} ${WORKDIR_PATH}

RUN python -m pip install --no-cache-dir --upgrade pip

WORKDIR ${WORKDIR_PATH}

# ===============================
#  STAGE: development
# ===============================
FROM base as development
ENV ENVIRONMENT="development"
ENV SHELL="/bin/bash"
ENV USE_BUILTIN_RIPGREP="0"

RUN apk add --no-cache \
  git \
  bash \
  libgcc \
  libstdc++ \
  ripgrep 

USER ${USER_NAME}

# ===============================
#  STAGE: production
# ===============================
FROM base as production

ENV ENVIRONMENT="production"

COPY ./ ${WORKDIR_PATH}/

RUN pip install --no-cache-dir -r requirements.txt

RUN chown -R ${USER_NAME}:${GROUP_NAME} /home/${USER_NAME}

USER ${USER_NAME}

EXPOSE 8000

CMD uvicorn main:app --host 0.0.0.0 --port 8000 --app-dir ${WORKDIR_PATH}/src --log-level warning

HEALTHCHECK NONE

# ===============================
#  STAGE: default
# ===============================
FROM production as default