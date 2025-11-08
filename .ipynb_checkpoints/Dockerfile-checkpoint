# 基础镜像：NVIDIA CUDA 12.4 Runtime + Ubuntu 22.04
FROM nvidia/cuda:12.4.0-runtime-ubuntu22.04

# 防止安装时交互
ENV DEBIAN_FRONTEND=noninteractive
# pip 优先安装 wheel 包
ENV PIP_PREFER_BINARY=1
# Python 输出不缓冲
ENV PYTHONUNBUFFERED=1
# CMake 并行编译
ENV CMAKE_BUILD_PARALLEL_LEVEL=4

# ===== 安装 Python 3.11 + 常用工具 =====
RUN apt-get update && apt-get install -y \
    software-properties-common \
    git \
    wget \
    libgl1 \
    libglib2.0-0 && \
    add-apt-repository ppa:deadsnakes/ppa -y && \
    apt-get update && apt-get install -y \
    python3.11 \
    python3.11-venv \
    python3.11-distutils \
    python3-pip && \
    ln -sf /usr/bin/python3.11 /usr/bin/python && \
    ln -sf /usr/bin/pip3 /usr/bin/pip && \
    apt-get autoremove -y && apt-get clean -y && rm -rf /var/lib/apt/lists/*

# ===== 安装 uv（更快的 pip）=====
RUN pip install --no-cache-dir uv

# ===== 安装 comfy-cli =====
RUN uv pip install --upgrade comfy-cli --system

# ===== 安装运行时依赖 =====
RUN uv pip install runpod requests --system

# ===== 拷贝代码 =====
COPY rp_handler.py /rp_handler.py
COPY start.sh /start.sh

# ===== 处理脚本换行符并授权执行 =====
RUN apt-get update && apt-get install -y dos2unix && rm -rf /var/lib/apt/lists/* && \
    dos2unix /start.sh && chmod +x /start.sh

# ===== 启动入口 =====
ENTRYPOINT ["/start.sh"]
