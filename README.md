# avw-admin

```bash
    # create virtualenv in dev container
    python -m venv .venv

    # Install dependencies in dev container
    pip install -r requirements.txt

    # Run api
    uvicorn main:app --host 0.0.0.0 --port 8000 --app-dir ${WORKDIR_PATH}/src --log-level warning
```