FROM python:3.11-slim@sha256:<approved-image-digest>

WORKDIR /app

COPY instruction.md /app/
COPY access.log /app/
COPY verifier /app/verifier
COPY tests /app/tests

RUN chmod +x /app/verifier /app/tests/test.sh

CMD ["/bin/bash"]