#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
python_bin="${GCA_CUDA_PYTHON:-${repo_root}/.venv/bin/python}"
cache_root="${GCA_CUDA_OPENCV_ROOT:-${repo_root}/.cache/gcav4-cuda-opencv}"
cuda_arch="${GCA_CUDA_ARCH_BIN:-12.0}"
build_jobs="${GCA_CUDA_BUILD_JOBS:-6}"
opencv_tag="4.13.0"
source_dir="${cache_root}/opencv"
contrib_dir="${cache_root}/opencv_contrib"
build_dir="${cache_root}/build"
install_dir="${cache_root}/install"

if [[ ! -x "${python_bin}" ]]; then
    echo "Python environment not found: ${python_bin}" >&2
    exit 2
fi
if ! command -v nvcc >/dev/null 2>&1; then
    echo "CUDA nvcc is not on PATH" >&2
    exit 2
fi

python_include="$(${python_bin} -c 'import sysconfig; print(sysconfig.get_path("include"))')"
python_libdir="$(${python_bin} -c 'import sysconfig; print(sysconfig.get_config_var("LIBDIR") or "")')"
python_ldlibrary="$(${python_bin} -c 'import sysconfig; print(sysconfig.get_config_var("LDLIBRARY") or "")')"
python_site="$(${python_bin} -c 'import sys; print(f"lib/python{sys.version_info.major}.{sys.version_info.minor}/site-packages")')"
python_library="${python_libdir}/${python_ldlibrary}"

mkdir -p "${cache_root}"
if [[ ! -d "${source_dir}/.git" ]]; then
    git clone --depth 1 --branch "${opencv_tag}" \
        https://github.com/opencv/opencv.git "${source_dir}"
fi
if [[ ! -d "${contrib_dir}/.git" ]]; then
    git clone --depth 1 --filter=blob:none --sparse --branch "${opencv_tag}" \
        https://github.com/opencv/opencv_contrib.git "${contrib_dir}"
fi
git -C "${contrib_dir}" sparse-checkout set \
    modules/cudev modules/cudaarithm modules/cudaimgproc modules/cudafilters \
    modules/cudawarping

cmake -S "${source_dir}" -B "${build_dir}" \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX="${install_dir}" \
    -DWITH_CUDA=ON -DWITH_CUDNN=OFF -DWITH_OPENCL=OFF \
    -DCUDA_ARCH_BIN="${cuda_arch}" -DCUDA_ARCH_PTX= \
    -DOPENCV_EXTRA_MODULES_PATH="${contrib_dir}/modules" \
    -DBUILD_LIST=core,imgproc,imgcodecs,python3,python_bindings_generator,cudaarithm,cudaimgproc,cudafilters,cudawarping,cudev \
    -DBUILD_opencv_apps=OFF -DBUILD_TESTS=OFF -DBUILD_PERF_TESTS=OFF \
    -DBUILD_EXAMPLES=OFF -DBUILD_DOCS=OFF -DBUILD_opencv_python2=OFF \
    -DBUILD_opencv_python3=ON -DPYTHON3_EXECUTABLE="${python_bin}" \
    -DPYTHON3_INCLUDE_PATH="${python_include}" \
    -DPYTHON3_LIBRARY="${python_library}" \
    -DOPENCV_PYTHON3_INSTALL_PATH="${python_site}"
cmake --build "${build_dir}" --target install -j "${build_jobs}"
printf 'CUDA OpenCV installed under %s\n' "${install_dir}"
printf 'Run with:\nPYTHONPATH=%s/%s LD_LIBRARY_PATH=%s/lib:%s .venv/bin/python -m tools.gcav4_cuda_smoke\n' \
    "${install_dir}" "${python_site}" "${install_dir}" "$(dirname "$(dirname "$(command -v nvcc)")")/lib64"
