# Pin the controller base image so the generated-code runtime can be rebuilt
# offline from the already cached, provenance-identified OCI image.
FROM python:3.12-slim@sha256:09f7da3bc104798d0afb40bc08d23ab2da20a76130cec1f2ef170848f5d85217
RUN mkdir -p /opt/gca && python -m pip install --no-cache-dir \
    Pillow==13.0.0 numpy==2.2.6 opencv-python-headless==4.12.0.88
USER 65534:65534
WORKDIR /tmp
