# Build manifest for image: datascience-notebook:e51895bcbdbc

## Build Info

- Build timestamp: 2024-08-30T09:39:13Z
- Docker image: `quay.io/jupyter/datascience-notebook:e51895bcbdbc`
- Docker image size: 6.05GB
- Git commit SHA: [e51895bcbdbcec97eb52798b952190a30a02707a](https://github.com/jupyter/docker-stacks/commit/e51895bcbdbcec97eb52798b952190a30a02707a)
- Git commit message:

```text
Upgrade to Ubuntu 24.04 Image base (#2131)

* fixed

* Update .github/workflows/docker-build-test-upload.yml

* Only remove user with uid 1000 if it exists

* Update Dockerfile

* Update Dockerfile

---------

Co-authored-by: Ayaz Salikhov <mathbunnyru@users.noreply.github.com>
```

## Python Packages

Python 3.11.9

`mamba info --quiet`:

```text
          mamba version : 1.5.8
     active environment : None
       user config file : /home/jovyan/.condarc
 populated config files : /opt/conda/.condarc
          conda version : 24.7.1
    conda-build version : not installed
         python version : 3.11.9.final.0
                 solver : libmamba (default)
       virtual packages : __archspec=1=zen2
                          __conda=24.7.1=0
                          __glibc=2.39=0
                          __linux=6.5.0=0
                          __unix=0=0
       base environment : /opt/conda  (writable)
      conda av data dir : /opt/conda/etc/conda
  conda av metadata url : None
           channel URLs : https://conda.anaconda.org/conda-forge/linux-64
                          https://conda.anaconda.org/conda-forge/noarch
          package cache : /opt/conda/pkgs
                          /home/jovyan/.conda/pkgs
       envs directories : /opt/conda/envs
                          /home/jovyan/.conda/envs
               platform : linux-64
             user-agent : conda/24.7.1 requests/2.32.3 CPython/3.11.9 Linux/6.5.0-1025-azure ubuntu/24.04.1 glibc/2.39 solver/libmamba conda-libmamba-solver/24.7.0 libmambapy/1.5.8
                UID:GID : 1000:100
             netrc file : None
           offline mode : False
```

`mamba list`:

```text
# packages in environment at /opt/conda:
#
# Name                    Version                   Build  Channel
_libgcc_mutex             0.1                 conda_forge    conda-forge
_openmp_mutex             4.5                  2_kmp_llvm    conda-forge
_r-mutex                  1.0.1               anacondar_1    conda-forge
_sysroot_linux-64_curr_repodata_hack 3                   h69a702a_16    conda-forge
aiohappyeyeballs          2.4.0              pyhd8ed1ab_0    conda-forge
aiohttp                   3.10.5          py311h61187de_0    conda-forge
aiosignal                 1.3.1              pyhd8ed1ab_0    conda-forge
alembic                   1.13.2             pyhd8ed1ab_0    conda-forge
altair                    5.4.1              pyhd8ed1ab_0    conda-forge
annotated-types           0.7.0              pyhd8ed1ab_0    conda-forge
anyio                     4.4.0              pyhd8ed1ab_0    conda-forge
aom                       3.9.1                hac33072_0    conda-forge
archspec                  0.2.3              pyhd8ed1ab_0    conda-forge
argon2-cffi               23.1.0             pyhd8ed1ab_0    conda-forge
argon2-cffi-bindings      21.2.0          py311h459d7ec_4    conda-forge
arrow                     1.3.0              pyhd8ed1ab_0    conda-forge
asttokens                 2.4.1              pyhd8ed1ab_0    conda-forge
async-lru                 2.0.4              pyhd8ed1ab_0    conda-forge
async_generator           1.10               pyhd8ed1ab_1    conda-forge
attrs                     24.2.0             pyh71513ae_0    conda-forge
aws-c-auth                0.7.26               hc36b679_2    conda-forge
aws-c-cal                 0.7.4                h2abdd08_0    conda-forge
aws-c-common              0.9.27               h4bc722e_0    conda-forge
aws-c-compression         0.2.19               haa50ccc_0    conda-forge
aws-c-event-stream        0.4.3                h570d160_0    conda-forge
aws-c-http                0.8.8                h9b61739_1    conda-forge
aws-c-io                  0.14.18              h49c7fd3_7    conda-forge
aws-c-mqtt                0.10.4              h5c8269d_18    conda-forge
aws-c-s3                  0.6.4               h77088c0_11    conda-forge
aws-c-sdkutils            0.1.19               h038f3f9_2    conda-forge
aws-checksums             0.1.18              h038f3f9_10    conda-forge
aws-crt-cpp               0.28.1               hf262114_0    conda-forge
aws-sdk-cpp               1.11.379             h78fd8ce_7    conda-forge
azure-core-cpp            1.13.0               h935415a_0    conda-forge
azure-identity-cpp        1.8.0                hd126650_2    conda-forge
azure-storage-blobs-cpp   12.12.0              hd2e3451_0    conda-forge
azure-storage-common-cpp  12.7.0               h10ac4d7_1    conda-forge
azure-storage-files-datalake-cpp 12.11.0              h325d260_1    conda-forge
babel                     2.14.0             pyhd8ed1ab_0    conda-forge
beautifulsoup4            4.12.3             pyha770c72_0    conda-forge
binutils_impl_linux-64    2.40                 ha1999f0_7    conda-forge
blas                      2.123                  openblas    conda-forge
blas-devel                3.9.0           23_linux64_openblas    conda-forge
bleach                    6.1.0              pyhd8ed1ab_0    conda-forge
blinker                   1.8.2              pyhd8ed1ab_0    conda-forge
blosc                     1.21.6               hef167b5_0    conda-forge
bokeh                     3.5.2              pyhd8ed1ab_0    conda-forge
boltons                   24.0.0             pyhd8ed1ab_0    conda-forge
bottleneck                1.4.0           py311h18e1886_1    conda-forge
brotli                    1.1.0                hd590300_1    conda-forge
brotli-bin                1.1.0                hd590300_1    conda-forge
brotli-python             1.1.0           py311hb755f60_1    conda-forge
brunsli                   0.1                  h9c3ff4c_0    conda-forge
bwidget                   1.9.14               ha770c72_1    conda-forge
bzip2                     1.0.8                h4bc722e_7    conda-forge
c-ares                    1.33.1               heb4867d_0    conda-forge
c-blosc2                  2.15.1               hc57e6cf_0    conda-forge
ca-certificates           2024.7.4             hbcca054_0    conda-forge
cached-property           1.5.2                hd8ed1ab_1    conda-forge
cached_property           1.5.2              pyha770c72_1    conda-forge
cairo                     1.18.0               hebfffa5_3    conda-forge
certifi                   2024.7.4           pyhd8ed1ab_0    conda-forge
certipy                   0.1.3              pyhd8ed1ab_1    conda-forge
cffi                      1.17.0          py311hf29c0ef_1    conda-forge
charls                    2.4.2                h59595ed_0    conda-forge
charset-normalizer        3.3.2              pyhd8ed1ab_0    conda-forge
click                     8.1.7           unix_pyh707e725_0    conda-forge
cloudpickle               3.0.0              pyhd8ed1ab_0    conda-forge
colorama                  0.4.6              pyhd8ed1ab_0    conda-forge
comm                      0.2.2              pyhd8ed1ab_0    conda-forge
conda                     24.7.1          py311h38be061_0    conda-forge
conda-libmamba-solver     24.7.0             pyhd8ed1ab_0    conda-forge
conda-package-handling    2.3.0              pyh7900ff3_0    conda-forge
conda-package-streaming   0.10.0             pyhd8ed1ab_0    conda-forge
configurable-http-proxy   4.6.2                hbf95b10_1    conda-forge
contourpy                 1.3.0           py311hd18a35c_0    conda-forge
cryptography              43.0.0          py311hc6616f6_0    conda-forge
curl                      8.9.1                h18eb788_0    conda-forge
cycler                    0.12.1             pyhd8ed1ab_0    conda-forge
cython                    3.0.11          py311hfdbb021_1    conda-forge
cytoolz                   0.12.3          py311h459d7ec_0    conda-forge
dask                      2024.8.1           pyhd8ed1ab_0    conda-forge
dask-core                 2024.8.1           pyhd8ed1ab_0    conda-forge
dask-expr                 1.1.11             pyhd8ed1ab_0    conda-forge
dav1d                     1.2.1                hd590300_0    conda-forge
debugpy                   1.8.5           py311hf86e51f_0    conda-forge
decorator                 5.1.1              pyhd8ed1ab_0    conda-forge
defusedxml                0.7.1              pyhd8ed1ab_0    conda-forge
dill                      0.3.8              pyhd8ed1ab_0    conda-forge
distributed               2024.8.1           pyhd8ed1ab_0    conda-forge
distro                    1.9.0              pyhd8ed1ab_0    conda-forge
entrypoints               0.4                pyhd8ed1ab_0    conda-forge
et_xmlfile                1.1.0              pyhd8ed1ab_0    conda-forge
exceptiongroup            1.2.2              pyhd8ed1ab_0    conda-forge
executing                 2.0.1              pyhd8ed1ab_0    conda-forge
expat                     2.6.2                h59595ed_0    conda-forge
fmt                       10.2.1               h00ab1b0_0    conda-forge
font-ttf-dejavu-sans-mono 2.37                 hab24e00_0    conda-forge
font-ttf-inconsolata      3.000                h77eed37_0    conda-forge
font-ttf-source-code-pro  2.038                h77eed37_0    conda-forge
font-ttf-ubuntu           0.83                 h77eed37_2    conda-forge
fontconfig                2.14.2               h14ed4e7_0    conda-forge
fonts-conda-ecosystem     1                             0    conda-forge
fonts-conda-forge         1                             0    conda-forge
fonttools                 4.53.1          py311h61187de_0    conda-forge
fqdn                      1.5.1              pyhd8ed1ab_0    conda-forge
freetype                  2.12.1               h267a509_2    conda-forge
fribidi                   1.0.10               h36c2ea0_0    conda-forge
frozendict                2.4.4           py311h331c9d8_0    conda-forge
frozenlist                1.4.1           py311h459d7ec_0    conda-forge
fsspec                    2024.6.1           pyhff2d567_0    conda-forge
gcc_impl_linux-64         14.1.0               h3c94d91_1    conda-forge
gflags                    2.2.2             he1b5a44_1004    conda-forge
gfortran_impl_linux-64    14.1.0               he4a1faa_1    conda-forge
giflib                    5.2.2                hd590300_0    conda-forge
gitdb                     4.0.11             pyhd8ed1ab_0    conda-forge
gitpython                 3.1.43             pyhd8ed1ab_0    conda-forge
glog                      0.7.1                hbabe93e_0    conda-forge
gmp                       6.3.0                hac33072_2    conda-forge
gmpy2                     2.1.5           py311hc4f1f91_1    conda-forge
graphite2                 1.3.13            h59595ed_1003    conda-forge
greenlet                  3.0.3           py311hb755f60_0    conda-forge
gsl                       2.7                  he838d99_0    conda-forge
gxx_impl_linux-64         14.1.0               h8d00ecb_1    conda-forge
h11                       0.14.0             pyhd8ed1ab_0    conda-forge
h2                        4.1.0              pyhd8ed1ab_0    conda-forge
h5py                      3.11.0          nompi_py311h439e445_102    conda-forge
harfbuzz                  9.0.0                hda332d3_1    conda-forge
hdf5                      1.14.3          nompi_hdf9ad27_105    conda-forge
hpack                     4.0.0              pyh9f0ad1d_0    conda-forge
httpcore                  1.0.5              pyhd8ed1ab_0    conda-forge
httpx                     0.27.2             pyhd8ed1ab_0    conda-forge
hyperframe                6.0.1              pyhd8ed1ab_0    conda-forge
icu                       75.1                 he02047a_0    conda-forge
idna                      3.8                pyhd8ed1ab_0    conda-forge
imagecodecs               2024.6.1        py311h732c098_3    conda-forge
imageio                   2.35.1             pyh12aca89_0    conda-forge
importlib-metadata        8.4.0              pyha770c72_0    conda-forge
importlib_metadata        8.4.0                hd8ed1ab_0    conda-forge
importlib_resources       6.4.4              pyhd8ed1ab_0    conda-forge
ipykernel                 6.29.5             pyh3099207_0    conda-forge
ipympl                    0.9.4              pyhd8ed1ab_0    conda-forge
ipython                   8.26.0             pyh707e725_0    conda-forge
ipython_genutils          0.2.0              pyhd8ed1ab_1    conda-forge
ipywidgets                8.1.5              pyhd8ed1ab_0    conda-forge
isoduration               20.11.0            pyhd8ed1ab_0    conda-forge
jedi                      0.19.1             pyhd8ed1ab_0    conda-forge
jinja2                    3.1.4              pyhd8ed1ab_0    conda-forge
joblib                    1.4.2              pyhd8ed1ab_0    conda-forge
json5                     0.9.25             pyhd8ed1ab_0    conda-forge
jsonpatch                 1.33               pyhd8ed1ab_0    conda-forge
jsonpointer               3.0.0           py311h38be061_0    conda-forge
jsonschema                4.23.0             pyhd8ed1ab_0    conda-forge
jsonschema-specifications 2023.12.1          pyhd8ed1ab_0    conda-forge
jsonschema-with-format-nongpl 4.23.0               hd8ed1ab_0    conda-forge
jupyter-lsp               2.2.5              pyhd8ed1ab_0    conda-forge
jupyter-pluto-proxy       0.1.2              pyhd8ed1ab_0    conda-forge
jupyter-server-mathjax    0.2.6              pyh5bfe37b_1    conda-forge
jupyter-server-proxy      4.4.0              pyhd8ed1ab_0    conda-forge
jupyter_client            8.6.2              pyhd8ed1ab_0    conda-forge
jupyter_core              5.7.2           py311h38be061_0    conda-forge
jupyter_events            0.10.0             pyhd8ed1ab_0    conda-forge
jupyter_server            2.14.2             pyhd8ed1ab_0    conda-forge
jupyter_server_terminals  0.5.3              pyhd8ed1ab_0    conda-forge
jupyterhub                5.1.0              pyh31011fe_0    conda-forge
jupyterhub-base           5.1.0              pyh31011fe_0    conda-forge
jupyterlab                4.2.5              pyhd8ed1ab_0    conda-forge
jupyterlab-git            0.50.1             pyhd8ed1ab_1    conda-forge
jupyterlab_pygments       0.3.0              pyhd8ed1ab_1    conda-forge
jupyterlab_server         2.27.3             pyhd8ed1ab_0    conda-forge
jupyterlab_widgets        3.0.13             pyhd8ed1ab_0    conda-forge
jxrlib                    1.1                  hd590300_3    conda-forge
kernel-headers_linux-64   3.10.0              h4a8ded7_16    conda-forge
keyutils                  1.6.1                h166bdaf_0    conda-forge
kiwisolver                1.4.5           py311hd18a35c_2    conda-forge
krb5                      1.21.3               h659f571_0    conda-forge
lazy-loader               0.4                pyhd8ed1ab_1    conda-forge
lazy_loader               0.4                pyhd8ed1ab_1    conda-forge
lcms2                     2.16                 hb7c19ff_0    conda-forge
ld_impl_linux-64          2.40                 hf3520f5_7    conda-forge
lerc                      4.0.0                h27087fc_0    conda-forge
libabseil                 20240116.2      cxx17_he02047a_1    conda-forge
libaec                    1.1.3                h59595ed_0    conda-forge
libarchive                3.7.4                hfca40fe_0    conda-forge
libarrow                  17.0.0          h4d600e8_12_cpu    conda-forge
libarrow-acero            17.0.0          h5888daf_12_cpu    conda-forge
libarrow-dataset          17.0.0          h5888daf_12_cpu    conda-forge
libarrow-substrait        17.0.0          hf54134d_12_cpu    conda-forge
libavif16                 1.1.1                h104a339_1    conda-forge
libblas                   3.9.0           23_linux64_openblas    conda-forge
libbrotlicommon           1.1.0                hd590300_1    conda-forge
libbrotlidec              1.1.0                hd590300_1    conda-forge
libbrotlienc              1.1.0                hd590300_1    conda-forge
libcblas                  3.9.0           23_linux64_openblas    conda-forge
libcrc32c                 1.1.2                h9c3ff4c_0    conda-forge
libcurl                   8.9.1                hdb1bdb2_0    conda-forge
libdeflate                1.21                 h4bc722e_0    conda-forge
libedit                   3.1.20191231         he28a2e2_2    conda-forge
libev                     4.33                 hd590300_2    conda-forge
libevent                  2.1.12               hf998b51_1    conda-forge
libexpat                  2.6.2                h59595ed_0    conda-forge
libffi                    3.4.2                h7f98852_5    conda-forge
libgcc                    14.1.0               h77fa898_1    conda-forge
libgcc-devel_linux-64     14.1.0             h5d3d1c9_101    conda-forge
libgcc-ng                 14.1.0               h69a702a_1    conda-forge
libgfortran               14.1.0               h69a702a_1    conda-forge
libgfortran-ng            14.1.0               h69a702a_1    conda-forge
libgfortran5              14.1.0               hc5f4f2c_1    conda-forge
libgit2                   1.8.1                he8d1d4c_1    conda-forge
libglib                   2.80.3               h315aac3_2    conda-forge
libgomp                   14.1.0               h77fa898_1    conda-forge
libgoogle-cloud           2.28.0               h26d7fe4_0    conda-forge
libgoogle-cloud-storage   2.28.0               ha262f82_0    conda-forge
libgrpc                   1.62.2               h15f2491_0    conda-forge
libhwy                    1.1.0                h00ab1b0_0    conda-forge
libiconv                  1.17                 hd590300_2    conda-forge
libjpeg-turbo             3.0.0                hd590300_1    conda-forge
libjxl                    0.10.3               h66b40c8_0    conda-forge
liblapack                 3.9.0           23_linux64_openblas    conda-forge
liblapacke                3.9.0           23_linux64_openblas    conda-forge
libllvm14                 14.0.6               hcd5def8_4    conda-forge
libmamba                  1.5.8                had39da4_0    conda-forge
libmambapy                1.5.8           py311hf2555c7_0    conda-forge
libnghttp2                1.58.0               h47da74e_1    conda-forge
libnsl                    2.0.1                hd590300_0    conda-forge
libopenblas               0.3.27          pthreads_hac2b453_1    conda-forge
libparquet                17.0.0          h39682fd_12_cpu    conda-forge
libpng                    1.6.43               h2797004_0    conda-forge
libprotobuf               4.25.3               h08a7969_0    conda-forge
libre2-11                 2023.09.01           h5a48ba9_2    conda-forge
libsanitizer              14.1.0               hcba0ae0_1    conda-forge
libsodium                 1.0.18               h36c2ea0_1    conda-forge
libsolv                   0.7.30               h3509ff9_0    conda-forge
libsqlite                 3.46.0               hde9e2c9_0    conda-forge
libssh2                   1.11.0               h0841786_0    conda-forge
libstdcxx                 14.1.0               hc0a3c3a_1    conda-forge
libstdcxx-devel_linux-64  14.1.0             h5d3d1c9_101    conda-forge
libstdcxx-ng              14.1.0               h4852527_1    conda-forge
libthrift                 0.20.0               h0e7cc3e_1    conda-forge
libtiff                   4.6.0                h46a8edc_4    conda-forge
libutf8proc               2.8.0                h166bdaf_0    conda-forge
libuuid                   2.38.1               h0b41bf4_0    conda-forge
libuv                     1.48.0               hd590300_0    conda-forge
libwebp-base              1.4.0                hd590300_0    conda-forge
libxcb                    1.16                 hb9d3cd8_1    conda-forge
libxcrypt                 4.4.36               hd590300_1    conda-forge
libxml2                   2.12.7               he7c6b58_4    conda-forge
libzlib                   1.3.1                h4ab18f5_1    conda-forge
libzopfli                 1.0.3                h9c3ff4c_0    conda-forge
llvm-openmp               18.1.8               hf5423f3_1    conda-forge
llvmlite                  0.43.0          py311hbde99c3_0    conda-forge
locket                    1.0.0              pyhd8ed1ab_0    conda-forge
lz4                       4.3.3           py311h38e4bf4_0    conda-forge
lz4-c                     1.9.4                hcb278e6_0    conda-forge
lzo                       2.10              hd590300_1001    conda-forge
make                      4.4.1                hb9d3cd8_0    conda-forge
mako                      1.3.5              pyhd8ed1ab_0    conda-forge
mamba                     1.5.8           py311h3072747_0    conda-forge
markupsafe                2.1.5           py311h9ecbd09_1    conda-forge
matplotlib-base           3.9.2           py311h74b4f7c_0    conda-forge
matplotlib-inline         0.1.7              pyhd8ed1ab_0    conda-forge
menuinst                  2.1.2           py311h38be061_0    conda-forge
mistune                   3.0.2              pyhd8ed1ab_0    conda-forge
mpc                       1.3.1                h24ddda3_0    conda-forge
mpfr                      4.2.1                h38ae2d0_2    conda-forge
mpmath                    1.3.0              pyhd8ed1ab_0    conda-forge
msgpack-python            1.0.8           py311h52f7536_0    conda-forge
multidict                 6.0.5           py311h459d7ec_0    conda-forge
munkres                   1.1.4              pyh9f0ad1d_0    conda-forge
narwhals                  1.5.5              pyhd8ed1ab_0    conda-forge
nbclassic                 1.1.0              pyhd8ed1ab_0    conda-forge
nbclient                  0.10.0             pyhd8ed1ab_0    conda-forge
nbconvert-core            7.16.4             pyhd8ed1ab_1    conda-forge
nbdime                    4.0.1              pyhd8ed1ab_0    conda-forge
nbformat                  5.10.4             pyhd8ed1ab_0    conda-forge
ncurses                   6.5                  he02047a_1    conda-forge
nest-asyncio              1.6.0              pyhd8ed1ab_0    conda-forge
networkx                  3.3                pyhd8ed1ab_1    conda-forge
nodejs                    22.7.0               hf235a45_0    conda-forge
nomkl                     1.0                  h5ca1d4c_0    conda-forge
notebook                  7.2.2              pyhd8ed1ab_0    conda-forge
notebook-shim             0.2.4              pyhd8ed1ab_0    conda-forge
numba                     0.60.0          py311h4bc866e_0    conda-forge
numexpr                   2.10.0          py311h8d05612_100    conda-forge
numpy                     2.0.2           py311h71ddf71_0    conda-forge
oauthlib                  3.2.2              pyhd8ed1ab_0    conda-forge
openblas                  0.3.27          pthreads_h9eca1d5_1    conda-forge
openjpeg                  2.5.2                h488ebb8_0    conda-forge
openpyxl                  3.1.5           py311h459d7ec_0    conda-forge
openssl                   3.3.1                hb9d3cd8_3    conda-forge
orc                       2.0.2                h669347b_0    conda-forge
overrides                 7.7.0              pyhd8ed1ab_0    conda-forge
packaging                 24.1               pyhd8ed1ab_0    conda-forge
pamela                    1.2.0              pyhff2d567_0    conda-forge
pandas                    2.2.2           py311h14de704_1    conda-forge
pandoc                    3.3                  ha770c72_0    conda-forge
pandocfilters             1.5.0              pyhd8ed1ab_0    conda-forge
pango                     1.54.0               h4c5309f_1    conda-forge
parso                     0.8.4              pyhd8ed1ab_0    conda-forge
partd                     1.4.2              pyhd8ed1ab_0    conda-forge
patsy                     0.5.6              pyhd8ed1ab_0    conda-forge
pcre2                     10.44                hba22ea6_2    conda-forge
pexpect                   4.9.0              pyhd8ed1ab_0    conda-forge
pickleshare               0.7.5                   py_1003    conda-forge
pillow                    10.4.0          py311h82a398c_0    conda-forge
pip                       24.2               pyh8b19718_1    conda-forge
pixman                    0.43.2               h59595ed_0    conda-forge
pkgutil-resolve-name      1.3.10             pyhd8ed1ab_1    conda-forge
platformdirs              4.2.2              pyhd8ed1ab_0    conda-forge
pluggy                    1.5.0              pyhd8ed1ab_0    conda-forge
prometheus_client         0.20.0             pyhd8ed1ab_0    conda-forge
prompt-toolkit            3.0.47             pyha770c72_0    conda-forge
protobuf                  4.25.3          py311h7b78aeb_0    conda-forge
psutil                    6.0.0           py311h331c9d8_0    conda-forge
pthread-stubs             0.4               h36c2ea0_1001    conda-forge
ptyprocess                0.7.0              pyhd3deb0d_0    conda-forge
pure_eval                 0.2.3              pyhd8ed1ab_0    conda-forge
py-cpuinfo                9.0.0              pyhd8ed1ab_0    conda-forge
pyarrow                   17.0.0          py311hbd00459_1    conda-forge
pyarrow-core              17.0.0          py311h4510849_1_cpu    conda-forge
pyarrow-hotfix            0.6                pyhd8ed1ab_0    conda-forge
pybind11-abi              4                    hd8ed1ab_3    conda-forge
pycosat                   0.6.6           py311h459d7ec_0    conda-forge
pycparser                 2.22               pyhd8ed1ab_0    conda-forge
pycurl                    7.45.3          py311h3393d6f_1    conda-forge
pydantic                  2.8.2              pyhd8ed1ab_0    conda-forge
pydantic-core             2.20.1          py311hb3a8bbb_0    conda-forge
pygments                  2.18.0             pyhd8ed1ab_0    conda-forge
pyjwt                     2.9.0              pyhd8ed1ab_1    conda-forge
pyopenssl                 24.2.1             pyhd8ed1ab_2    conda-forge
pyparsing                 3.1.4              pyhd8ed1ab_0    conda-forge
pysocks                   1.7.1              pyha2e5f31_6    conda-forge
pytables                  3.10.1          py311h17fbfd3_1    conda-forge
python                    3.11.9          hb806964_0_cpython    conda-forge
python-dateutil           2.9.0              pyhd8ed1ab_0    conda-forge
python-fastjsonschema     2.20.0             pyhd8ed1ab_0    conda-forge
python-json-logger        2.0.7              pyhd8ed1ab_0    conda-forge
python-tzdata             2024.1             pyhd8ed1ab_0    conda-forge
python_abi                3.11                    5_cp311    conda-forge
pytz                      2024.1             pyhd8ed1ab_0    conda-forge
pywavelets                1.7.0           py311h07ce7c0_0    conda-forge
pyyaml                    6.0.2           py311h61187de_0    conda-forge
pyzmq                     26.2.0          py311h7deb3e3_0    conda-forge
qhull                     2020.2               h434a139_5    conda-forge
r-askpass                 1.2.0             r43hb1dbf0f_1    conda-forge
r-assertthat              0.2.1             r43hc72bb7e_5    conda-forge
r-backports               1.5.0             r43hb1dbf0f_1    conda-forge
r-base                    4.3.3               h9967228_14    conda-forge
r-base64enc               0.1_3           r43hb1dbf0f_1007    conda-forge
r-bit                     4.0.5             r43hb1dbf0f_2    conda-forge
r-bit64                   4.0.5             r43hb1dbf0f_3    conda-forge
r-bitops                  1.0_8             r43hdb488b9_0    conda-forge
r-blob                    1.2.4             r43hc72bb7e_2    conda-forge
r-brew                    1.0_10            r43hc72bb7e_1    conda-forge
r-brio                    1.1.5             r43hb1dbf0f_1    conda-forge
r-broom                   1.0.6             r43hc72bb7e_1    conda-forge
r-bslib                   0.8.0             r43hc72bb7e_0    conda-forge
r-cachem                  1.1.0             r43hb1dbf0f_1    conda-forge
r-callr                   3.7.6             r43hc72bb7e_1    conda-forge
r-caret                   6.0_94            r43hdb488b9_2    conda-forge
r-cellranger              1.1.0           r43hc72bb7e_1007    conda-forge
r-class                   7.3_22            r43hb1dbf0f_2    conda-forge
r-cli                     3.6.3             r43h0d4f4ea_1    conda-forge
r-clipr                   0.8.0             r43hc72bb7e_3    conda-forge
r-clock                   0.7.1             r43h0d4f4ea_0    conda-forge
r-codetools               0.2_20            r43hc72bb7e_1    conda-forge
r-colorspace              2.1_1             r43hdb488b9_0    conda-forge
r-commonmark              1.9.1             r43hb1dbf0f_1    conda-forge
r-conflicted              1.2.0             r43h785f33e_2    conda-forge
r-cpp11                   0.5.0             r43hc72bb7e_0    conda-forge
r-crayon                  1.5.3             r43hc72bb7e_1    conda-forge
r-credentials             2.0.1             r43hc72bb7e_1    conda-forge
r-curl                    5.2.1             r43h6b349a7_1    conda-forge
r-data.table              1.15.4            r43h5f06984_1    conda-forge
r-dbi                     1.2.3             r43hc72bb7e_1    conda-forge
r-dbplyr                  2.5.0             r43hc72bb7e_1    conda-forge
r-desc                    1.4.3             r43hc72bb7e_1    conda-forge
r-devtools                2.4.5             r43hc72bb7e_3    conda-forge
r-diagram                 1.6.5             r43ha770c72_3    conda-forge
r-dials                   1.3.0             r43hc72bb7e_0    conda-forge
r-dicedesign              1.10              r43hb1dbf0f_1    conda-forge
r-diffobj                 0.3.5             r43hb1dbf0f_3    conda-forge
r-digest                  0.6.37            r43h0d4f4ea_0    conda-forge
r-dofuture                1.0.1             r43hc72bb7e_1    conda-forge
r-downlit                 0.4.4             r43hc72bb7e_1    conda-forge
r-dplyr                   1.1.4             r43h0d4f4ea_1    conda-forge
r-dtplyr                  1.3.1             r43hc72bb7e_2    conda-forge
r-e1071                   1.7_14            r43h0d4f4ea_1    conda-forge
r-ellipsis                0.3.2             r43hb1dbf0f_3    conda-forge
r-evaluate                0.24.0            r43hc72bb7e_1    conda-forge
r-fansi                   1.0.6             r43hb1dbf0f_1    conda-forge
r-farver                  2.1.2             r43ha18555a_1    conda-forge
r-fastmap                 1.2.0             r43ha18555a_1    conda-forge
r-fontawesome             0.5.2             r43hc72bb7e_1    conda-forge
r-forcats                 1.0.0             r43hc72bb7e_2    conda-forge
r-foreach                 1.5.2             r43hc72bb7e_3    conda-forge
r-forecast                8.23.0            r43h4387864_1    conda-forge
r-fracdiff                1.5_3             r43h5ac96c0_1    conda-forge
r-fs                      1.6.4             r43ha18555a_1    conda-forge
r-furrr                   0.3.1             r43hc72bb7e_3    conda-forge
r-future                  1.34.0            r43h785f33e_0    conda-forge
r-future.apply            1.11.2            r43hc72bb7e_1    conda-forge
r-gargle                  1.5.2             r43h785f33e_1    conda-forge
r-generics                0.1.3             r43hc72bb7e_3    conda-forge
r-gert                    2.1.1             r43h83af2bd_0    conda-forge
r-ggplot2                 3.5.1             r43hc72bb7e_1    conda-forge
r-gh                      1.4.1             r43hc72bb7e_1    conda-forge
r-gitcreds                0.1.2             r43hc72bb7e_3    conda-forge
r-globals                 0.16.3            r43hc72bb7e_1    conda-forge
r-glue                    1.7.0             r43hb1dbf0f_1    conda-forge
r-googledrive             2.1.1             r43hc72bb7e_2    conda-forge
r-googlesheets4           1.1.1             r43h785f33e_2    conda-forge
r-gower                   1.0.1             r43hb1dbf0f_2    conda-forge
r-gpfit                   1.0_8             r43hc72bb7e_4    conda-forge
r-gtable                  0.3.5             r43hc72bb7e_1    conda-forge
r-hardhat                 1.4.0             r43hc72bb7e_1    conda-forge
r-haven                   2.5.4             r43h0d4f4ea_1    conda-forge
r-hexbin                  1.28.3            r43hbcb9c34_2    conda-forge
r-highr                   0.11              r43hc72bb7e_1    conda-forge
r-hms                     1.1.3             r43hc72bb7e_2    conda-forge
r-htmltools               0.5.8.1           r43ha18555a_1    conda-forge
r-htmlwidgets             1.6.4             r43h785f33e_3    conda-forge
r-httpuv                  1.6.15            r43ha18555a_1    conda-forge
r-httr                    1.4.7             r43hc72bb7e_1    conda-forge
r-httr2                   1.0.3             r43hc72bb7e_0    conda-forge
r-ids                     1.0.1             r43hc72bb7e_4    conda-forge
r-infer                   1.0.7             r43hc72bb7e_1    conda-forge
r-ini                     0.3.1           r43hc72bb7e_1006    conda-forge
r-ipred                   0.9_15            r43hdb488b9_1    conda-forge
r-irdisplay               1.1               r43hd8ed1ab_3    conda-forge
r-irkernel                1.3.2             r43h785f33e_2    conda-forge
r-isoband                 0.2.7             r43ha18555a_3    conda-forge
r-iterators               1.0.14            r43hc72bb7e_3    conda-forge
r-jquerylib               0.1.4             r43hc72bb7e_3    conda-forge
r-jsonlite                1.8.8             r43hb1dbf0f_1    conda-forge
r-kernsmooth              2.23_24           r43hc2011d3_1    conda-forge
r-knitr                   1.48              r43hc72bb7e_0    conda-forge
r-labeling                0.4.3             r43hc72bb7e_1    conda-forge
r-later                   1.3.2             r43ha18555a_1    conda-forge
r-lattice                 0.22_6            r43hb1dbf0f_1    conda-forge
r-lava                    1.8.0             r43hc72bb7e_0    conda-forge
r-lhs                     1.2.0             r43h0d4f4ea_0    conda-forge
r-lifecycle               1.0.4             r43hc72bb7e_1    conda-forge
r-listenv                 0.9.1             r43hc72bb7e_1    conda-forge
r-lmtest                  0.9_40            r43hbcb9c34_3    conda-forge
r-lubridate               1.9.3             r43hdb488b9_1    conda-forge
r-magrittr                2.0.3             r43hb1dbf0f_3    conda-forge
r-mass                    7.3_60.0.1        r43hb1dbf0f_1    conda-forge
r-matrix                  1.6_5             r43he966344_1    conda-forge
r-memoise                 2.0.1             r43hc72bb7e_3    conda-forge
r-mgcv                    1.9_1             r43h0d28552_1    conda-forge
r-mime                    0.12              r43hb1dbf0f_3    conda-forge
r-miniui                  0.1.1.1         r43hc72bb7e_1005    conda-forge
r-modeldata               1.4.0             r43hc72bb7e_1    conda-forge
r-modelenv                0.1.1             r43hc72bb7e_2    conda-forge
r-modelmetrics            1.2.2.2           r43h0d4f4ea_4    conda-forge
r-modelr                  0.1.11            r43hc72bb7e_2    conda-forge
r-munsell                 0.5.1             r43hc72bb7e_1    conda-forge
r-nlme                    3.1_165           r43hbcb9c34_1    conda-forge
r-nnet                    7.3_19            r43hb1dbf0f_2    conda-forge
r-numderiv                2016.8_1.1        r43hc72bb7e_6    conda-forge
r-nycflights13            1.0.2             r43h785f33e_4    conda-forge
r-openssl                 2.2.1             r43h5bbf899_0    conda-forge
r-parallelly              1.38.0            r43hdb488b9_0    conda-forge
r-parsnip                 1.2.1             r43hc72bb7e_1    conda-forge
r-patchwork               1.2.0             r43hc72bb7e_1    conda-forge
r-pbdzmq                  0.3_11            r43h2a40ca3_1    conda-forge
r-pillar                  1.9.0             r43hc72bb7e_2    conda-forge
r-pkgbuild                1.4.4             r43hc72bb7e_1    conda-forge
r-pkgconfig               2.0.3             r43hc72bb7e_4    conda-forge
r-pkgdown                 2.1.0             r43hc72bb7e_1    conda-forge
r-pkgload                 1.4.0             r43hc72bb7e_0    conda-forge
r-plogr                   0.2.0           r43hc72bb7e_1006    conda-forge
r-plyr                    1.8.9             r43ha18555a_1    conda-forge
r-praise                  1.0.0           r43hc72bb7e_1008    conda-forge
r-prettyunits             1.2.0             r43hc72bb7e_1    conda-forge
r-proc                    1.18.5            r43ha18555a_1    conda-forge
r-processx                3.8.4             r43hb1dbf0f_1    conda-forge
r-prodlim                 2024.06.25        r43h0d4f4ea_1    conda-forge
r-profvis                 0.3.8             r43hdb488b9_4    conda-forge
r-progress                1.2.3             r43hc72bb7e_1    conda-forge
r-progressr               0.14.0            r43hc72bb7e_1    conda-forge
r-promises                1.3.0             r43ha18555a_1    conda-forge
r-proxy                   0.4_27            r43hb1dbf0f_3    conda-forge
r-ps                      1.7.7             r43hdb488b9_0    conda-forge
r-purrr                   1.0.2             r43hdb488b9_1    conda-forge
r-quadprog                1.5_8             r43hc2011d3_6    conda-forge
r-quantmod                0.4.26            r43hc72bb7e_1    conda-forge
r-r6                      2.5.1             r43hc72bb7e_3    conda-forge
r-ragg                    1.3.2             r43h6bbb899_1    conda-forge
r-randomforest            4.7_1.1           r43hbcb9c34_3    conda-forge
r-rappdirs                0.3.3             r43hb1dbf0f_3    conda-forge
r-rcmdcheck               1.4.0             r43h785f33e_3    conda-forge
r-rcolorbrewer            1.1_3             r43h785f33e_3    conda-forge
r-rcpp                    1.0.13            r43h0d4f4ea_0    conda-forge
r-rcpparmadillo           14.0.0_1          r43hb424bfc_2    conda-forge
r-rcurl                   1.98_1.16         r43h6b349a7_0    conda-forge
r-readr                   2.1.5             r43h0d4f4ea_1    conda-forge
r-readxl                  1.4.3             r43he58e087_1    conda-forge
r-recipes                 1.1.0             r43hc72bb7e_1    conda-forge
r-rematch                 2.0.0             r43hc72bb7e_1    conda-forge
r-rematch2                2.1.2             r43hc72bb7e_4    conda-forge
r-remotes                 2.5.0             r43hc72bb7e_1    conda-forge
r-repr                    1.1.7             r43h785f33e_1    conda-forge
r-reprex                  2.1.1             r43hc72bb7e_1    conda-forge
r-reshape2                1.4.4             r43h0d4f4ea_4    conda-forge
r-rlang                   1.1.4             r43ha18555a_1    conda-forge
r-rmarkdown               2.28              r43hc72bb7e_0    conda-forge
r-rodbc                   1.3_23            r43hdb488b9_1    conda-forge
r-roxygen2                7.3.2             r43h0d4f4ea_1    conda-forge
r-rpart                   4.1.23            r43hb1dbf0f_1    conda-forge
r-rprojroot               2.0.4             r43hc72bb7e_1    conda-forge
r-rsample                 1.2.1             r43hc72bb7e_1    conda-forge
r-rsqlite                 2.3.7             r43h0d4f4ea_0    conda-forge
r-rstudioapi              0.16.0            r43hc72bb7e_1    conda-forge
r-rversions               2.1.2             r43hc72bb7e_3    conda-forge
r-rvest                   1.0.4             r43hc72bb7e_1    conda-forge
r-sass                    0.4.9             r43ha18555a_1    conda-forge
r-scales                  1.3.0             r43hc72bb7e_1    conda-forge
r-selectr                 0.4_2             r43hc72bb7e_4    conda-forge
r-sessioninfo             1.2.2             r43hc72bb7e_3    conda-forge
r-sfd                     0.1.0             r43hc72bb7e_1    conda-forge
r-shape                   1.4.6.1           r43ha770c72_1    conda-forge
r-shiny                   1.9.1             r43h785f33e_0    conda-forge
r-slider                  0.3.1             r43h0d4f4ea_1    conda-forge
r-sourcetools             0.1.7_1           r43ha18555a_2    conda-forge
r-squarem                 2021.1            r43hc72bb7e_3    conda-forge
r-stringi                 1.8.4             r43h33cde33_3    conda-forge
r-stringr                 1.5.1             r43h785f33e_1    conda-forge
r-survival                3.7_0             r43hdb488b9_1    conda-forge
r-sys                     3.4.2             r43hb1dbf0f_2    conda-forge
r-systemfonts             1.1.0             r43h38d38ca_1    conda-forge
r-testthat                3.2.1.1           r43h0d4f4ea_1    conda-forge
r-textshaping             0.4.0             r43ha47bcaa_2    conda-forge
r-tibble                  3.2.1             r43hdb488b9_3    conda-forge
r-tidymodels              1.2.0             r43hc72bb7e_0    conda-forge
r-tidyr                   1.3.1             r43h0d4f4ea_1    conda-forge
r-tidyselect              1.2.1             r43hc72bb7e_1    conda-forge
r-tidyverse               2.0.0             r43h785f33e_2    conda-forge
r-timechange              0.3.0             r43ha18555a_1    conda-forge
r-timedate                4032.109          r43hc72bb7e_1    conda-forge
r-tinytex                 0.52              r43hc72bb7e_0    conda-forge
r-tseries                 0.10_57           r43hc1c2603_0    conda-forge
r-ttr                     0.24.4            r43hdb488b9_1    conda-forge
r-tune                    1.2.1             r43hc72bb7e_0    conda-forge
r-tzdb                    0.4.0             r43ha18555a_2    conda-forge
r-urca                    1.3_4             r43hbcb9c34_1    conda-forge
r-urlchecker              1.0.1             r43hc72bb7e_3    conda-forge
r-usethis                 3.0.0             r43hc72bb7e_0    conda-forge
r-utf8                    1.2.4             r43hb1dbf0f_1    conda-forge
r-uuid                    1.2_1             r43hdb488b9_0    conda-forge
r-vctrs                   0.6.5             r43h0d4f4ea_1    conda-forge
r-viridislite             0.4.2             r43hc72bb7e_2    conda-forge
r-vroom                   1.6.5             r43h0d4f4ea_1    conda-forge
r-waldo                   0.5.3             r43hc72bb7e_0    conda-forge
r-warp                    0.2.1             r43hb1dbf0f_1    conda-forge
r-whisker                 0.4.1             r43hc72bb7e_2    conda-forge
r-withr                   3.0.1             r43hc72bb7e_0    conda-forge
r-workflows               1.1.4             r43hc72bb7e_1    conda-forge
r-workflowsets            1.1.0             r43h785f33e_0    conda-forge
r-xfun                    0.47              r43h0d4f4ea_0    conda-forge
r-xml2                    1.3.6             r43h8194278_2    conda-forge
r-xopen                   1.0.1             r43hc72bb7e_1    conda-forge
r-xtable                  1.8_4             r43hc72bb7e_6    conda-forge
r-xts                     0.14.0            r43hb1dbf0f_1    conda-forge
r-yaml                    2.3.10            r43hdb488b9_0    conda-forge
r-yardstick               1.3.1             r43hdb488b9_1    conda-forge
r-zip                     2.3.1             r43hb1dbf0f_1    conda-forge
r-zoo                     1.8_12            r43hb1dbf0f_2    conda-forge
rav1e                     0.6.6                he8a937b_2    conda-forge
re2                       2023.09.01           h7f4b329_2    conda-forge
readline                  8.2                  h8228510_1    conda-forge
referencing               0.35.1             pyhd8ed1ab_0    conda-forge
reproc                    14.2.4.post0         hd590300_1    conda-forge
reproc-cpp                14.2.4.post0         h59595ed_1    conda-forge
requests                  2.32.3             pyhd8ed1ab_0    conda-forge
rfc3339-validator         0.1.4              pyhd8ed1ab_0    conda-forge
rfc3986-validator         0.1.1              pyh9f0ad1d_0    conda-forge
rpds-py                   0.20.0          py311hb3a8bbb_0    conda-forge
rpy2                      3.5.11          py311r43h1f0f07a_3    conda-forge
ruamel.yaml               0.18.6          py311h459d7ec_0    conda-forge
ruamel.yaml.clib          0.2.8           py311h459d7ec_0    conda-forge
s2n                       1.5.1                h3400bea_0    conda-forge
scikit-image              0.24.0          py311h044e617_2    conda-forge
scikit-learn              1.5.1           py311hd632256_0    conda-forge
scipy                     1.14.1          py311he1f765f_0    conda-forge
seaborn                   0.13.2               hd8ed1ab_2    conda-forge
seaborn-base              0.13.2             pyhd8ed1ab_2    conda-forge
sed                       4.8                  he412f7d_0    conda-forge
send2trash                1.8.3              pyh0d859eb_0    conda-forge
setuptools                72.2.0             pyhd8ed1ab_0    conda-forge
simpervisor               1.0.0              pyhd8ed1ab_0    conda-forge
simplegeneric             0.8.1                      py_1    conda-forge
six                       1.16.0             pyh6c4a22f_0    conda-forge
smmap                     5.0.0              pyhd8ed1ab_0    conda-forge
snappy                    1.2.1                ha2e4443_0    conda-forge
sniffio                   1.3.1              pyhd8ed1ab_0    conda-forge
sortedcontainers          2.4.0              pyhd8ed1ab_0    conda-forge
soupsieve                 2.5                pyhd8ed1ab_1    conda-forge
sqlalchemy                2.0.32          py311h61187de_0    conda-forge
stack_data                0.6.2              pyhd8ed1ab_0    conda-forge
statsmodels               0.14.2          py311h18e1886_0    conda-forge
svt-av1                   2.2.1                h5888daf_0    conda-forge
sympy                     1.13.2          pypyh2585a3b_103    conda-forge
sysroot_linux-64          2.17                h4a8ded7_16    conda-forge
tblib                     3.0.0              pyhd8ed1ab_0    conda-forge
terminado                 0.18.1             pyh0d859eb_0    conda-forge
threadpoolctl             3.5.0              pyhc1e730c_0    conda-forge
tifffile                  2024.8.28          pyhd8ed1ab_0    conda-forge
tinycss2                  1.3.0              pyhd8ed1ab_0    conda-forge
tk                        8.6.13          noxft_h4845f30_101    conda-forge
tktable                   2.10                 h8bc8fbc_6    conda-forge
tomli                     2.0.1              pyhd8ed1ab_0    conda-forge
toolz                     0.12.1             pyhd8ed1ab_0    conda-forge
tornado                   6.4.1           py311h9ecbd09_1    conda-forge
tqdm                      4.66.5             pyhd8ed1ab_0    conda-forge
traitlets                 5.14.3             pyhd8ed1ab_0    conda-forge
truststore                0.9.2              pyhd8ed1ab_0    conda-forge
types-python-dateutil     2.9.0.20240821     pyhd8ed1ab_0    conda-forge
typing-extensions         4.12.2               hd8ed1ab_0    conda-forge
typing_extensions         4.12.2             pyha770c72_0    conda-forge
typing_utils              0.1.0              pyhd8ed1ab_0    conda-forge
tzdata                    2024a                h8827d51_1    conda-forge
tzlocal                   5.2             py311h38be061_1    conda-forge
unixodbc                  2.3.12               h661eb56_0    conda-forge
uri-template              1.3.0              pyhd8ed1ab_0    conda-forge
urllib3                   2.2.2              pyhd8ed1ab_1    conda-forge
wcwidth                   0.2.13             pyhd8ed1ab_0    conda-forge
webcolors                 24.8.0             pyhd8ed1ab_0    conda-forge
webencodings              0.5.1              pyhd8ed1ab_2    conda-forge
websocket-client          1.8.0              pyhd8ed1ab_0    conda-forge
wheel                     0.44.0             pyhd8ed1ab_0    conda-forge
widgetsnbextension        4.0.13             pyhd8ed1ab_0    conda-forge
xlrd                      2.0.1              pyhd8ed1ab_3    conda-forge
xorg-kbproto              1.0.7             h7f98852_1002    conda-forge
xorg-libice               1.1.1                hd590300_0    conda-forge
xorg-libsm                1.2.4                h7391055_0    conda-forge
xorg-libx11               1.8.9                hb711507_1    conda-forge
xorg-libxau               1.0.11               hd590300_0    conda-forge
xorg-libxdmcp             1.1.3                h7f98852_0    conda-forge
xorg-libxext              1.3.4                h0b41bf4_2    conda-forge
xorg-libxrender           0.9.11               hd590300_0    conda-forge
xorg-libxt                1.3.0                hd590300_1    conda-forge
xorg-renderproto          0.11.1            h7f98852_1002    conda-forge
xorg-xextproto            7.3.0             h0b41bf4_1003    conda-forge
xorg-xproto               7.0.31            h7f98852_1007    conda-forge
xyzservices               2024.6.0           pyhd8ed1ab_0    conda-forge
xz                        5.2.6                h166bdaf_0    conda-forge
yaml                      0.2.5                h7f98852_2    conda-forge
yaml-cpp                  0.8.0                h59595ed_0    conda-forge
yarl                      1.9.4           py311h459d7ec_0    conda-forge
zeromq                    4.3.5                h75354e8_4    conda-forge
zfp                       1.0.1                hac33072_1    conda-forge
zict                      3.0.0              pyhd8ed1ab_0    conda-forge
zipp                      3.20.1             pyhd8ed1ab_0    conda-forge
zlib                      1.3.1                h4ab18f5_1    conda-forge
zlib-ng                   2.2.1                he02047a_0    conda-forge
zstandard                 0.23.0          py311h5cd10c7_0    conda-forge
zstd                      1.5.6                ha6fb4c9_0    conda-forge
```

## Apt Packages

`apt list --installed`:

```text
WARNING: apt does not have a stable CLI interface. Use with caution in scripts.

Listing...
adduser/now 3.137ubuntu1 all [installed,local]
apt/now 2.7.14build2 amd64 [installed,local]
base-files/now 13ubuntu10.1 amd64 [installed,local]
base-passwd/now 3.6.3build1 amd64 [installed,local]
bash/now 5.2.21-2ubuntu4 amd64 [installed,local]
binutils-common/now 2.42-4ubuntu2 amd64 [installed,local]
binutils-x86-64-linux-gnu/now 2.42-4ubuntu2 amd64 [installed,local]
binutils/now 2.42-4ubuntu2 amd64 [installed,local]
bsdutils/now 1:2.39.3-9ubuntu6.1 amd64 [installed,local]
build-essential/now 12.10ubuntu1 amd64 [installed,local]
bzip2/now 1.0.8-5.1build0.1 amd64 [installed,local]
ca-certificates/now 20240203 all [installed,local]
cm-super-minimal/now 0.3.4-17 all [installed,local]
cm-super/now 0.3.4-17 all [installed,local]
coreutils/now 9.4-3ubuntu6 amd64 [installed,local]
cpp-13-x86-64-linux-gnu/now 13.2.0-23ubuntu4 amd64 [installed,local]
cpp-13/now 13.2.0-23ubuntu4 amd64 [installed,local]
cpp-x86-64-linux-gnu/now 4:13.2.0-7ubuntu1 amd64 [installed,local]
cpp/now 4:13.2.0-7ubuntu1 amd64 [installed,local]
curl/now 8.5.0-2ubuntu10.3 amd64 [installed,local]
dash/now 0.5.12-6ubuntu5 amd64 [installed,local]
debconf/now 1.5.86ubuntu1 all [installed,local]
debianutils/now 5.17build1 amd64 [installed,local]
diffutils/now 1:3.10-1build1 amd64 [installed,local]
dpkg-dev/now 1.22.6ubuntu6.1 all [installed,local]
dpkg/now 1.22.6ubuntu6.1 amd64 [installed,local]
dvipng/now 1.15-1.1 amd64 [installed,local]
e2fsprogs/now 1.47.0-2.4~exp1ubuntu4.1 amd64 [installed,local]
ffmpeg/now 7:6.1.1-3ubuntu5 amd64 [installed,local]
findutils/now 4.9.0-5build1 amd64 [installed,local]
fontconfig-config/now 2.15.0-1.1ubuntu2 amd64 [installed,local]
fontconfig/now 2.15.0-1.1ubuntu2 amd64 [installed,local]
fonts-dejavu-core/now 2.37-8 all [installed,local]
fonts-dejavu-extra/now 2.37-8 all [installed,local]
fonts-dejavu-mono/now 2.37-8 all [installed,local]
fonts-dejavu/now 2.37-8 all [installed,local]
fonts-liberation/now 1:2.1.5-3 all [installed,local]
fonts-lmodern/now 2.005-1 all [installed,local]
fonts-urw-base35/now 20200910-8 all [installed,local]
g++-13-x86-64-linux-gnu/now 13.2.0-23ubuntu4 amd64 [installed,local]
g++-13/now 13.2.0-23ubuntu4 amd64 [installed,local]
g++-x86-64-linux-gnu/now 4:13.2.0-7ubuntu1 amd64 [installed,local]
g++/now 4:13.2.0-7ubuntu1 amd64 [installed,local]
gcc-13-base/now 13.2.0-23ubuntu4 amd64 [installed,local]
gcc-13-x86-64-linux-gnu/now 13.2.0-23ubuntu4 amd64 [installed,local]
gcc-13/now 13.2.0-23ubuntu4 amd64 [installed,local]
gcc-14-base/now 14-20240412-0ubuntu1 amd64 [installed,local]
gcc-x86-64-linux-gnu/now 4:13.2.0-7ubuntu1 amd64 [installed,local]
gcc/now 4:13.2.0-7ubuntu1 amd64 [installed,local]
gfortran-13-x86-64-linux-gnu/now 13.2.0-23ubuntu4 amd64 [installed,local]
gfortran-13/now 13.2.0-23ubuntu4 amd64 [installed,local]
gfortran-x86-64-linux-gnu/now 4:13.2.0-7ubuntu1 amd64 [installed,local]
gfortran/now 4:13.2.0-7ubuntu1 amd64 [installed,local]
ghostscript/now 10.02.1~dfsg1-0ubuntu7.3 amd64 [installed,local]
git-man/now 1:2.43.0-1ubuntu7.1 all [installed,local]
git/now 1:2.43.0-1ubuntu7.1 amd64 [installed,local]
gpgv/now 2.4.4-2ubuntu17 amd64 [installed,local]
grep/now 3.11-4build1 amd64 [installed,local]
gzip/now 1.12-1ubuntu3 amd64 [installed,local]
hostname/now 3.23+nmu2ubuntu2 amd64 [installed,local]
init-system-helpers/now 1.66ubuntu1 all [installed,local]
less/now 590-2ubuntu2.1 amd64 [installed,local]
libacl1/now 2.3.2-1build1 amd64 [installed,local]
libaom3/now 3.8.2-2ubuntu0.1 amd64 [installed,local]
libapache-pom-java/now 29-2 all [installed,local]
libapparmor1/now 4.0.1really4.0.0-beta3-0ubuntu0.1 amd64 [installed,local]
libapt-pkg6.0t64/now 2.7.14build2 amd64 [installed,local]
libasan8/now 14-20240412-0ubuntu1 amd64 [installed,local]
libasound2-data/now 1.2.11-1build2 all [installed,local]
libasound2t64/now 1.2.11-1build2 amd64 [installed,local]
libass9/now 1:0.17.1-2build1 amd64 [installed,local]
libassuan0/now 2.5.6-1build1 amd64 [installed,local]
libasyncns0/now 0.8-6build4 amd64 [installed,local]
libatomic1/now 14-20240412-0ubuntu1 amd64 [installed,local]
libattr1/now 1:2.5.2-1build1 amd64 [installed,local]
libaudit-common/now 1:3.1.2-2.1build1 all [installed,local]
libaudit1/now 1:3.1.2-2.1build1 amd64 [installed,local]
libavahi-client3/now 0.8-13ubuntu6 amd64 [installed,local]
libavahi-common-data/now 0.8-13ubuntu6 amd64 [installed,local]
libavahi-common3/now 0.8-13ubuntu6 amd64 [installed,local]
libavc1394-0/now 0.5.4-5build3 amd64 [installed,local]
libavcodec60/now 7:6.1.1-3ubuntu5 amd64 [installed,local]
libavdevice60/now 7:6.1.1-3ubuntu5 amd64 [installed,local]
libavfilter9/now 7:6.1.1-3ubuntu5 amd64 [installed,local]
libavformat60/now 7:6.1.1-3ubuntu5 amd64 [installed,local]
libavutil58/now 7:6.1.1-3ubuntu5 amd64 [installed,local]
libbinutils/now 2.42-4ubuntu2 amd64 [installed,local]
libblas3/now 3.12.0-3build1.1 amd64 [installed,local]
libblkid1/now 2.39.3-9ubuntu6.1 amd64 [installed,local]
libbluray2/now 1:1.3.4-1build1 amd64 [installed,local]
libbrotli1/now 1.1.0-2build2 amd64 [installed,local]
libbs2b0/now 3.1.0+dfsg-7build1 amd64 [installed,local]
libbsd0/now 0.12.1-1build1 amd64 [installed,local]
libbz2-1.0/now 1.0.8-5.1build0.1 amd64 [installed,local]
libc-bin/now 2.39-0ubuntu8.3 amd64 [installed,local]
libc-dev-bin/now 2.39-0ubuntu8.3 amd64 [installed,local]
libc6-dev/now 2.39-0ubuntu8.3 amd64 [installed,local]
libc6/now 2.39-0ubuntu8.3 amd64 [installed,local]
libcaca0/now 0.99.beta20-4build2 amd64 [installed,local]
libcairo-gobject2/now 1.18.0-3build1 amd64 [installed,local]
libcairo2/now 1.18.0-3build1 amd64 [installed,local]
libcap-ng0/now 0.8.4-2build2 amd64 [installed,local]
libcap2/now 1:2.66-5ubuntu2 amd64 [installed,local]
libcbor0.10/now 0.10.2-1.2ubuntu2 amd64 [installed,local]
libcc1-0/now 14-20240412-0ubuntu1 amd64 [installed,local]
libcdio-cdda2t64/now 10.2+2.0.1-1.1build2 amd64 [installed,local]
libcdio-paranoia2t64/now 10.2+2.0.1-1.1build2 amd64 [installed,local]
libcdio19t64/now 2.1.0-4.1ubuntu1.2 amd64 [installed,local]
libchromaprint1/now 1.5.1-5 amd64 [installed,local]
libcjson1/now 1.7.17-1 amd64 [installed,local]
libcodec2-1.2/now 1.2.0-2build1 amd64 [installed,local]
libcom-err2/now 1.47.0-2.4~exp1ubuntu4.1 amd64 [installed,local]
libcommons-logging-java/now 1.3.0-1ubuntu1 all [installed,local]
libcommons-parent-java/now 56-1 all [installed,local]
libcrypt-dev/now 1:4.4.36-4build1 amd64 [installed,local]
libcrypt1/now 1:4.4.36-4build1 amd64 [installed,local]
libctf-nobfd0/now 2.42-4ubuntu2 amd64 [installed,local]
libctf0/now 2.42-4ubuntu2 amd64 [installed,local]
libcups2t64/now 2.4.7-1.2ubuntu7.2 amd64 [installed,local]
libcurl3t64-gnutls/now 8.5.0-2ubuntu10.3 amd64 [installed,local]
libcurl4t64/now 8.5.0-2ubuntu10.3 amd64 [installed,local]
libdatrie1/now 0.2.13-3build1 amd64 [installed,local]
libdav1d7/now 1.4.1-1build1 amd64 [installed,local]
libdb5.3t64/now 5.3.28+dfsg2-7 amd64 [installed,local]
libdbus-1-3/now 1.14.10-4ubuntu4.1 amd64 [installed,local]
libdc1394-25/now 2.2.6-4build1 amd64 [installed,local]
libde265-0/now 1.0.15-1build3 amd64 [installed,local]
libdebconfclient0/now 0.271ubuntu3 amd64 [installed,local]
libdecor-0-0/now 0.2.2-1build2 amd64 [installed,local]
libdeflate0/now 1.19-1build1.1 amd64 [installed,local]
libdpkg-perl/now 1.22.6ubuntu6.1 all [installed,local]
libdrm-amdgpu1/now 2.4.120-2build1 amd64 [installed,local]
libdrm-common/now 2.4.120-2build1 all [installed,local]
libdrm-intel1/now 2.4.120-2build1 amd64 [installed,local]
libdrm-nouveau2/now 2.4.120-2build1 amd64 [installed,local]
libdrm-radeon1/now 2.4.120-2build1 amd64 [installed,local]
libdrm2/now 2.4.120-2build1 amd64 [installed,local]
libedit2/now 3.1-20230828-1build1 amd64 [installed,local]
libelf1t64/now 0.190-1.1build4 amd64 [installed,local]
liberror-perl/now 0.17029-2 all [installed,local]
libexpat1/now 2.6.1-2build1 amd64 [installed,local]
libext2fs2t64/now 1.47.0-2.4~exp1ubuntu4.1 amd64 [installed,local]
libffi8/now 3.4.6-1build1 amd64 [installed,local]
libfftw3-double3/now 3.3.10-1ubuntu3 amd64 [installed,local]
libfido2-1/now 1.14.0-1build3 amd64 [installed,local]
libflac12t64/now 1.4.3+ds-2.1ubuntu2 amd64 [installed,local]
libflite1/now 2.2-6build3 amd64 [installed,local]
libfontbox-java/now 1:1.8.16-5 all [installed,local]
libfontconfig1/now 2.15.0-1.1ubuntu2 amd64 [installed,local]
libfontenc1/now 1:1.1.8-1build1 amd64 [installed,local]
libfreetype6/now 2.13.2+dfsg-1build3 amd64 [installed,local]
libfribidi0/now 1.0.13-3build1 amd64 [installed,local]
libgbm1/now 24.0.9-0ubuntu0.1 amd64 [installed,local]
libgcc-13-dev/now 13.2.0-23ubuntu4 amd64 [installed,local]
libgcc-s1/now 14-20240412-0ubuntu1 amd64 [installed,local]
libgcrypt20/now 1.10.3-2build1 amd64 [installed,local]
libgd3/now 2.3.3-9ubuntu5 amd64 [installed,local]
libgdbm-compat4t64/now 1.23-5.1build1 amd64 [installed,local]
libgdbm6t64/now 1.23-5.1build1 amd64 [installed,local]
libgdk-pixbuf-2.0-0/now 2.42.10+dfsg-3ubuntu3.1 amd64 [installed,local]
libgdk-pixbuf2.0-common/now 2.42.10+dfsg-3ubuntu3.1 all [installed,local]
libgfortran-13-dev/now 13.2.0-23ubuntu4 amd64 [installed,local]
libgfortran5/now 14-20240412-0ubuntu1 amd64 [installed,local]
libgl1-mesa-dri/now 24.0.9-0ubuntu0.1 amd64 [installed,local]
libgl1/now 1.7.0-1build1 amd64 [installed,local]
libglapi-mesa/now 24.0.9-0ubuntu0.1 amd64 [installed,local]
libglib2.0-0t64/now 2.80.0-6ubuntu3.1 amd64 [installed,local]
libglvnd0/now 1.7.0-1build1 amd64 [installed,local]
libglx-mesa0/now 24.0.9-0ubuntu0.1 amd64 [installed,local]
libglx0/now 1.7.0-1build1 amd64 [installed,local]
libgme0/now 0.6.3-7build1 amd64 [installed,local]
libgmp10/now 2:6.3.0+dfsg-2ubuntu6 amd64 [installed,local]
libgnutls30t64/now 3.8.3-1.1ubuntu3.2 amd64 [installed,local]
libgomp1/now 14-20240412-0ubuntu1 amd64 [installed,local]
libgpg-error0/now 1.47-3build2 amd64 [installed,local]
libgprofng0/now 2.42-4ubuntu2 amd64 [installed,local]
libgraphite2-3/now 1.3.14-2build1 amd64 [installed,local]
libgs-common/now 10.02.1~dfsg1-0ubuntu7.3 all [installed,local]
libgs10-common/now 10.02.1~dfsg1-0ubuntu7.3 all [installed,local]
libgs10/now 10.02.1~dfsg1-0ubuntu7.3 amd64 [installed,local]
libgsm1/now 1.0.22-1build1 amd64 [installed,local]
libgssapi-krb5-2/now 1.20.1-6ubuntu2.1 amd64 [installed,local]
libharfbuzz0b/now 8.3.0-2build2 amd64 [installed,local]
libheif-plugin-aomdec/now 1.17.6-1ubuntu4 amd64 [installed,local]
libheif-plugin-libde265/now 1.17.6-1ubuntu4 amd64 [installed,local]
libheif1/now 1.17.6-1ubuntu4 amd64 [installed,local]
libhogweed6t64/now 3.9.1-2.2build1.1 amd64 [installed,local]
libhwasan0/now 14-20240412-0ubuntu1 amd64 [installed,local]
libhwy1t64/now 1.0.7-8.1build1 amd64 [installed,local]
libice6/now 2:1.0.10-1build3 amd64 [installed,local]
libicu74/now 74.2-1ubuntu3.1 amd64 [installed,local]
libidn12/now 1.42-1build1 amd64 [installed,local]
libidn2-0/now 2.3.7-2build1 amd64 [installed,local]
libiec61883-0/now 1.2.0-6build1 amd64 [installed,local]
libijs-0.35/now 0.35-15.1build1 amd64 [installed,local]
libisl23/now 0.26-3build1 amd64 [installed,local]
libitm1/now 14-20240412-0ubuntu1 amd64 [installed,local]
libjack-jackd2-0/now 1.9.21~dfsg-3ubuntu3 amd64 [installed,local]
libjansson4/now 2.14-2build2 amd64 [installed,local]
libjbig0/now 2.1-6.1ubuntu2 amd64 [installed,local]
libjbig2dec0/now 0.20-1build3 amd64 [installed,local]
libjpeg-turbo8/now 2.1.5-2ubuntu2 amd64 [installed,local]
libjpeg8/now 8c-2ubuntu11 amd64 [installed,local]
libjxl0.7/now 0.7.0-10.2ubuntu6 amd64 [installed,local]
libk5crypto3/now 1.20.1-6ubuntu2.1 amd64 [installed,local]
libkeyutils1/now 1.6.3-3build1 amd64 [installed,local]
libkpathsea6/now 2023.20230311.66589-9build3 amd64 [installed,local]
libkrb5-3/now 1.20.1-6ubuntu2.1 amd64 [installed,local]
libkrb5support0/now 1.20.1-6ubuntu2.1 amd64 [installed,local]
liblapack3/now 3.12.0-3build1.1 amd64 [installed,local]
liblcms2-2/now 2.14-2build1 amd64 [installed,local]
libldap2/now 2.6.7+dfsg-1~exp1ubuntu8 amd64 [installed,local]
liblerc4/now 4.0.0+ds-4ubuntu2 amd64 [installed,local]
liblilv-0-0/now 0.24.22-1build1 amd64 [installed,local]
libllvm17t64/now 1:17.0.6-9ubuntu1 amd64 [installed,local]
liblsan0/now 14-20240412-0ubuntu1 amd64 [installed,local]
liblua5.4-0/now 5.4.6-3build2 amd64 [installed,local]
liblz4-1/now 1.9.4-1build1.1 amd64 [installed,local]
liblzma5/now 5.6.1+really5.4.5-1build0.1 amd64 [installed,local]
libmbedcrypto7t64/now 2.28.8-1 amd64 [installed,local]
libmd0/now 1.1.0-2build1 amd64 [installed,local]
libmount1/now 2.39.3-9ubuntu6.1 amd64 [installed,local]
libmp3lame0/now 3.100-6build1 amd64 [installed,local]
libmpc3/now 1.3.1-1build1 amd64 [installed,local]
libmpfr6/now 4.2.1-1build1 amd64 [installed,local]
libmpg123-0t64/now 1.32.5-1ubuntu1 amd64 [installed,local]
libmysofa1/now 1.3.2+dfsg-2ubuntu2 amd64 [installed,local]
libncursesw6/now 6.4+20240113-1ubuntu2 amd64 [installed,local]
libnettle8t64/now 3.9.1-2.2build1.1 amd64 [installed,local]
libnghttp2-14/now 1.59.0-1ubuntu0.1 amd64 [installed,local]
libnorm1t64/now 1.5.9+dfsg-3.1build1 amd64 [installed,local]
libnpth0t64/now 1.6-3.1build1 amd64 [installed,local]
libnuma1/now 2.0.18-1build1 amd64 [installed,local]
libogg0/now 1.3.5-3build1 amd64 [installed,local]
libopenal-data/now 1:1.23.1-4build1 all [installed,local]
libopenal1/now 1:1.23.1-4build1 amd64 [installed,local]
libopenjp2-7/now 2.5.0-2build3 amd64 [installed,local]
libopenmpt0t64/now 0.7.3-1.1build3 amd64 [installed,local]
libopus0/now 1.4-1build1 amd64 [installed,local]
libp11-kit0/now 0.25.3-4ubuntu2.1 amd64 [installed,local]
libpam-modules-bin/now 1.5.3-5ubuntu5.1 amd64 [installed,local]
libpam-modules/now 1.5.3-5ubuntu5.1 amd64 [installed,local]
libpam-runtime/now 1.5.3-5ubuntu5.1 all [installed,local]
libpam0g/now 1.5.3-5ubuntu5.1 amd64 [installed,local]
libpango-1.0-0/now 1.52.1+ds-1build1 amd64 [installed,local]
libpangocairo-1.0-0/now 1.52.1+ds-1build1 amd64 [installed,local]
libpangoft2-1.0-0/now 1.52.1+ds-1build1 amd64 [installed,local]
libpaper-utils/now 1.1.29build1 amd64 [installed,local]
libpaper1/now 1.1.29build1 amd64 [installed,local]
libpciaccess0/now 0.17-3build1 amd64 [installed,local]
libpcre2-8-0/now 10.42-4ubuntu2 amd64 [installed,local]
libpdfbox-java/now 1:1.8.16-5 all [installed,local]
libperl5.38t64/now 5.38.2-3.2build2 amd64 [installed,local]
libpgm-5.3-0t64/now 5.3.128~dfsg-2.1build1 amd64 [installed,local]
libpixman-1-0/now 0.42.2-1build1 amd64 [installed,local]
libplacebo338/now 6.338.2-2build1 amd64 [installed,local]
libpng16-16t64/now 1.6.43-5build1 amd64 [installed,local]
libpocketsphinx3/now 0.8.0+real5prealpha+1-15ubuntu5 amd64 [installed,local]
libpostproc57/now 7:6.1.1-3ubuntu5 amd64 [installed,local]
libpotrace0/now 1.16-2build1 amd64 [installed,local]
libproc2-0/now 2:4.0.4-4ubuntu3 amd64 [installed,local]
libpsl5t64/now 0.21.2-1.1build1 amd64 [installed,local]
libptexenc1/now 2023.20230311.66589-9build3 amd64 [installed,local]
libpulse0/now 1:16.1+dfsg1-2ubuntu10 amd64 [installed,local]
libpython3-stdlib/now 3.12.3-0ubuntu2 amd64 [installed,local]
libpython3.12-minimal/now 3.12.3-1ubuntu0.1 amd64 [installed,local]
libpython3.12-stdlib/now 3.12.3-1ubuntu0.1 amd64 [installed,local]
libquadmath0/now 14-20240412-0ubuntu1 amd64 [installed,local]
librabbitmq4/now 0.11.0-1build2 amd64 [installed,local]
librav1e0/now 0.7.1-2 amd64 [installed,local]
libraw1394-11/now 2.1.2-2build3 amd64 [installed,local]
libreadline8t64/now 8.2-4build1 amd64 [installed,local]
librist4/now 0.2.10+dfsg-2 amd64 [installed,local]
librsvg2-2/now 2.58.0+dfsg-1build1 amd64 [installed,local]
librtmp1/now 2.4+20151223.gitfa8646d.1-2build7 amd64 [installed,local]
librubberband2/now 3.3.0+dfsg-2build1 amd64 [installed,local]
libsamplerate0/now 0.2.2-4build1 amd64 [installed,local]
libsasl2-2/now 2.1.28+dfsg1-5ubuntu3.1 amd64 [installed,local]
libsasl2-modules-db/now 2.1.28+dfsg1-5ubuntu3.1 amd64 [installed,local]
libsdl2-2.0-0/now 2.30.0+dfsg-1build3 amd64 [installed,local]
libseccomp2/now 2.5.5-1ubuntu3.1 amd64 [installed,local]
libselinux1/now 3.5-2ubuntu2 amd64 [installed,local]
libsemanage-common/now 3.5-1build5 all [installed,local]
libsemanage2/now 3.5-1build5 amd64 [installed,local]
libsensors-config/now 1:3.6.0-9build1 all [installed,local]
libsensors5/now 1:3.6.0-9build1 amd64 [installed,local]
libsepol2/now 3.5-2build1 amd64 [installed,local]
libserd-0-0/now 0.32.2-1 amd64 [installed,local]
libsframe1/now 2.42-4ubuntu2 amd64 [installed,local]
libsharpyuv0/now 1.3.2-0.4build3 amd64 [installed,local]
libshine3/now 3.1.1-2build1 amd64 [installed,local]
libslang2/now 2.3.3-3build2 amd64 [installed,local]
libsm6/now 2:1.2.3-1build3 amd64 [installed,local]
libsmartcols1/now 2.39.3-9ubuntu6.1 amd64 [installed,local]
libsnappy1v5/now 1.1.10-1build1 amd64 [installed,local]
libsndfile1/now 1.2.2-1ubuntu5 amd64 [installed,local]
libsndio7.0/now 1.9.0-0.3build3 amd64 [installed,local]
libsodium23/now 1.0.18-1build3 amd64 [installed,local]
libsord-0-0/now 0.16.16-2build1 amd64 [installed,local]
libsoxr0/now 0.1.3-4build3 amd64 [installed,local]
libspeex1/now 1.2.1-2ubuntu2 amd64 [installed,local]
libsphinxbase3t64/now 0.8+5prealpha+1-17build2 amd64 [installed,local]
libsqlite3-0/now 3.45.1-1ubuntu2 amd64 [installed,local]
libsratom-0-0/now 0.6.16-1build1 amd64 [installed,local]
libsrt1.5-gnutls/now 1.5.3-1build2 amd64 [installed,local]
libss2/now 1.47.0-2.4~exp1ubuntu4.1 amd64 [installed,local]
libssh-4/now 0.10.6-2build2 amd64 [installed,local]
libssh-gcrypt-4/now 0.10.6-2build2 amd64 [installed,local]
libssl3t64/now 3.0.13-0ubuntu3.3 amd64 [installed,local]
libstdc++-13-dev/now 13.2.0-23ubuntu4 amd64 [installed,local]
libstdc++6/now 14-20240412-0ubuntu1 amd64 [installed,local]
libsvtav1enc1d1/now 1.7.0+dfsg-2build1 amd64 [installed,local]
libswresample4/now 7:6.1.1-3ubuntu5 amd64 [installed,local]
libswscale7/now 7:6.1.1-3ubuntu5 amd64 [installed,local]
libsynctex2/now 2023.20230311.66589-9build3 amd64 [installed,local]
libsystemd0/now 255.4-1ubuntu8.4 amd64 [installed,local]
libtasn1-6/now 4.19.0-3build1 amd64 [installed,local]
libteckit0/now 2.5.12+ds1-1 amd64 [installed,local]
libtexlua53-5/now 2023.20230311.66589-9build3 amd64 [installed,local]
libthai-data/now 0.1.29-2build1 all [installed,local]
libthai0/now 0.1.29-2build1 amd64 [installed,local]
libtheora0/now 1.1.1+dfsg.1-16.1build3 amd64 [installed,local]
libtiff6/now 4.5.1+git230720-4ubuntu2.1 amd64 [installed,local]
libtinfo6/now 6.4+20240113-1ubuntu2 amd64 [installed,local]
libtsan2/now 14-20240412-0ubuntu1 amd64 [installed,local]
libtwolame0/now 0.4.0-2build3 amd64 [installed,local]
libubsan1/now 14-20240412-0ubuntu1 amd64 [installed,local]
libudev1/now 255.4-1ubuntu8.4 amd64 [installed,local]
libudfread0/now 1.1.2-1build1 amd64 [installed,local]
libunibreak5/now 5.1-2build1 amd64 [installed,local]
libunistring5/now 1.1-2build1 amd64 [installed,local]
libusb-1.0-0/now 2:1.0.27-1 amd64 [installed,local]
libuuid1/now 2.39.3-9ubuntu6.1 amd64 [installed,local]
libva-drm2/now 2.20.0-2build1 amd64 [installed,local]
libva-x11-2/now 2.20.0-2build1 amd64 [installed,local]
libva2/now 2.20.0-2build1 amd64 [installed,local]
libvdpau1/now 1.5-2build1 amd64 [installed,local]
libvidstab1.1/now 1.1.0-2build1 amd64 [installed,local]
libvorbis0a/now 1.3.7-1build3 amd64 [installed,local]
libvorbisenc2/now 1.3.7-1build3 amd64 [installed,local]
libvorbisfile3/now 1.3.7-1build3 amd64 [installed,local]
libvpl2/now 2023.3.0-1build1 amd64 [installed,local]
libvpx9/now 1.14.0-1ubuntu2.1 amd64 [installed,local]
libvulkan1/now 1.3.275.0-1build1 amd64 [installed,local]
libwayland-client0/now 1.22.0-2.1build1 amd64 [installed,local]
libwayland-cursor0/now 1.22.0-2.1build1 amd64 [installed,local]
libwayland-egl1/now 1.22.0-2.1build1 amd64 [installed,local]
libwayland-server0/now 1.22.0-2.1build1 amd64 [installed,local]
libwebp7/now 1.3.2-0.4build3 amd64 [installed,local]
libwebpmux3/now 1.3.2-0.4build3 amd64 [installed,local]
libx11-6/now 2:1.8.7-1build1 amd64 [installed,local]
libx11-data/now 2:1.8.7-1build1 all [installed,local]
libx11-xcb1/now 2:1.8.7-1build1 amd64 [installed,local]
libx264-164/now 2:0.164.3108+git31e19f9-1 amd64 [installed,local]
libx265-199/now 3.5-2build1 amd64 [installed,local]
libxau6/now 1:1.0.9-1build6 amd64 [installed,local]
libxaw7/now 2:1.0.14-1build2 amd64 [installed,local]
libxcb-dri2-0/now 1.15-1ubuntu2 amd64 [installed,local]
libxcb-dri3-0/now 1.15-1ubuntu2 amd64 [installed,local]
libxcb-glx0/now 1.15-1ubuntu2 amd64 [installed,local]
libxcb-present0/now 1.15-1ubuntu2 amd64 [installed,local]
libxcb-randr0/now 1.15-1ubuntu2 amd64 [installed,local]
libxcb-render0/now 1.15-1ubuntu2 amd64 [installed,local]
libxcb-shape0/now 1.15-1ubuntu2 amd64 [installed,local]
libxcb-shm0/now 1.15-1ubuntu2 amd64 [installed,local]
libxcb-sync1/now 1.15-1ubuntu2 amd64 [installed,local]
libxcb-xfixes0/now 1.15-1ubuntu2 amd64 [installed,local]
libxcb1/now 1.15-1ubuntu2 amd64 [installed,local]
libxcursor1/now 1:1.2.1-1build1 amd64 [installed,local]
libxdmcp6/now 1:1.1.3-0ubuntu6 amd64 [installed,local]
libxext6/now 2:1.3.4-1build2 amd64 [installed,local]
libxfixes3/now 1:6.0.0-2build1 amd64 [installed,local]
libxi6/now 2:1.8.1-1build1 amd64 [installed,local]
libxkbcommon0/now 1.6.0-1build1 amd64 [installed,local]
libxml2/now 2.9.14+dfsg-1.3ubuntu3 amd64 [installed,local]
libxmu6/now 2:1.1.3-3build2 amd64 [installed,local]
libxpm4/now 1:3.5.17-1build2 amd64 [installed,local]
libxrandr2/now 2:1.5.2-2build1 amd64 [installed,local]
libxrender1/now 1:0.9.10-1.1build1 amd64 [installed,local]
libxshmfence1/now 1.3-1build5 amd64 [installed,local]
libxss1/now 1:1.2.3-1build3 amd64 [installed,local]
libxt6t64/now 1:1.2.1-1.2build1 amd64 [installed,local]
libxv1/now 2:1.0.11-1.1build1 amd64 [installed,local]
libxvidcore4/now 2:1.3.7-1build1 amd64 [installed,local]
libxxf86vm1/now 1:1.1.4-1build4 amd64 [installed,local]
libxxhash0/now 0.8.2-2build1 amd64 [installed,local]
libyaml-0-2/now 0.2.5-1build1 amd64 [installed,local]
libzimg2/now 3.0.5+ds1-1build1 amd64 [installed,local]
libzix-0-0/now 0.4.2-2build1 amd64 [installed,local]
libzmq5/now 4.3.5-1build2 amd64 [installed,local]
libzstd1/now 1.5.5+dfsg2-2build1.1 amd64 [installed,local]
libzvbi-common/now 0.2.42-2 all [installed,local]
libzvbi0t64/now 0.2.42-2 amd64 [installed,local]
libzzip-0-13t64/now 0.13.72+dfsg.1-1.2build1 amd64 [installed,local]
linux-libc-dev/now 6.8.0-41.41 amd64 [installed,local]
locales/now 2.39-0ubuntu8.3 all [installed,local]
login/now 1:4.13+dfsg1-4ubuntu3 amd64 [installed,local]
logsave/now 1.47.0-2.4~exp1ubuntu4.1 amd64 [installed,local]
lto-disabled-list/now 47 all [installed,local]
make/now 4.3-4.1build2 amd64 [installed,local]
mawk/now 1.3.4.20240123-1build1 amd64 [installed,local]
media-types/now 10.1.0 all [installed,local]
mount/now 2.39.3-9ubuntu6.1 amd64 [installed,local]
nano-tiny/now 7.2-2build1 amd64 [installed,local]
ncurses-base/now 6.4+20240113-1ubuntu2 all [installed,local]
ncurses-bin/now 6.4+20240113-1ubuntu2 amd64 [installed,local]
netbase/now 6.4 all [installed,local]
ocl-icd-libopencl1/now 2.3.2-1build1 amd64 [installed,local]
openssh-client/now 1:9.6p1-3ubuntu13.5 amd64 [installed,local]
openssl/now 3.0.13-0ubuntu3.3 amd64 [installed,local]
pandoc-data/now 3.1.3-1 all [installed,local]
pandoc/now 3.1.3+ds-2 amd64 [installed,local]
passwd/now 1:4.13+dfsg1-4ubuntu3 amd64 [installed,local]
patch/now 2.7.6-7build3 amd64 [installed,local]
perl-base/now 5.38.2-3.2build2 amd64 [installed,local]
perl-modules-5.38/now 5.38.2-3.2build2 all [installed,local]
perl/now 5.38.2-3.2build2 amd64 [installed,local]
pfb2t1c2pfb/now 0.3-11build1 amd64 [installed,local]
poppler-data/now 0.4.12-1 all [installed,local]
preview-latex-style/now 13.2-1 all [installed,local]
procps/now 2:4.0.4-4ubuntu3 amd64 [installed,local]
python3-minimal/now 3.12.3-0ubuntu2 amd64 [installed,local]
python3.12-minimal/now 3.12.3-1ubuntu0.1 amd64 [installed,local]
python3.12/now 3.12.3-1ubuntu0.1 amd64 [installed,local]
python3/now 3.12.3-0ubuntu2 amd64 [installed,local]
readline-common/now 8.2-4build1 all [installed,local]
rpcsvc-proto/now 1.4.2-0ubuntu7 amd64 [installed,local]
run-one/now 1.17-0ubuntu2 all [installed,local]
sed/now 4.9-2build1 amd64 [installed,local]
sensible-utils/now 0.0.22 all [installed,local]
shared-mime-info/now 2.4-4 amd64 [installed,local]
sudo/now 1.9.15p5-3ubuntu5 amd64 [installed,local]
sysvinit-utils/now 3.08-6ubuntu3 amd64 [installed,local]
t1utils/now 1.41-4build3 amd64 [installed,local]
tar/now 1.35+dfsg-3build1 amd64 [installed,local]
teckit/now 2.5.12+ds1-1 amd64 [installed,local]
tex-common/now 6.18 all [installed,local]
texlive-base/now 2023.20240207-1 all [installed,local]
texlive-binaries/now 2023.20230311.66589-9build3 amd64 [installed,local]
texlive-fonts-recommended/now 2023.20240207-1 all [installed,local]
texlive-latex-base/now 2023.20240207-1 all [installed,local]
texlive-latex-extra/now 2023.20240207-1 all [installed,local]
texlive-latex-recommended/now 2023.20240207-1 all [installed,local]
texlive-pictures/now 2023.20240207-1 all [installed,local]
texlive-plain-generic/now 2023.20240207-1 all [installed,local]
texlive-xetex/now 2023.20240207-1 all [installed,local]
tini/now 0.19.0-1 amd64 [installed,local]
tipa/now 2:1.3-21 all [installed,local]
tzdata/now 2024a-3ubuntu1.1 all [installed,local]
ubuntu-keyring/now 2023.11.28.1 all [installed,local]
ucf/now 3.0043+nmu1 all [installed,local]
unzip/now 6.0-28ubuntu4 amd64 [installed,local]
util-linux/now 2.39.3-9ubuntu6.1 amd64 [installed,local]
vim-common/now 2:9.1.0016-1ubuntu7.1 all [installed,local]
vim-tiny/now 2:9.1.0016-1ubuntu7.1 amd64 [installed,local]
wget/now 1.21.4-1ubuntu4.1 amd64 [installed,local]
x11-common/now 1:7.7+23ubuntu3 all [installed,local]
xclip/now 0.13-3 amd64 [installed,local]
xdg-utils/now 1.1.3-4.1ubuntu3 all [installed,local]
xfonts-encodings/now 1:1.0.5-0ubuntu2 all [installed,local]
xfonts-utils/now 1:7.7+6build3 amd64 [installed,local]
xkb-data/now 2.41-2ubuntu1.1 all [installed,local]
xz-utils/now 5.6.1+really5.4.5-1build0.1 amd64 [installed,local]
zlib1g/now 1:1.3.dfsg-3.1ubuntu2.1 amd64 [installed,local]
```

## R Packages

`R --version`:

```text
R version 4.3.3 (2024-02-29) -- "Angel Food Cake"
Copyright (C) 2024 The R Foundation for Statistical Computing
Platform: x86_64-conda-linux-gnu (64-bit)

R is free software and comes with ABSOLUTELY NO WARRANTY.
You are welcome to redistribute it under the terms of the
GNU General Public License versions 2 or 3.
For more information about these matters see
https://www.gnu.org/licenses/.
```

`R --silent -e 'installed.packages(.Library)[, c(1,3)]'`:

```text
> installed.packages(.Library)[, c(1,3)]
              Package         Version
askpass       "askpass"       "1.2.0"
assertthat    "assertthat"    "0.2.1"
backports     "backports"     "1.5.0"
base          "base"          "4.3.3"
base64enc     "base64enc"     "0.1-3"
bit           "bit"           "4.0.5"
bit64         "bit64"         "4.0.5"
bitops        "bitops"        "1.0-8"
blob          "blob"          "1.2.4"
brew          "brew"          "1.0-10"
brio          "brio"          "1.1.5"
broom         "broom"         "1.0.6"
bslib         "bslib"         "0.8.0"
cachem        "cachem"        "1.1.0"
callr         "callr"         "3.7.6"
caret         "caret"         "6.0-94"
cellranger    "cellranger"    "1.1.0"
class         "class"         "7.3-22"
cli           "cli"           "3.6.3"
clipr         "clipr"         "0.8.0"
clock         "clock"         "0.7.1"
codetools     "codetools"     "0.2-20"
colorspace    "colorspace"    "2.1-1"
commonmark    "commonmark"    "1.9.1"
compiler      "compiler"      "4.3.3"
conflicted    "conflicted"    "1.2.0"
cpp11         "cpp11"         "0.5.0"
crayon        "crayon"        "1.5.3"
credentials   "credentials"   "2.0.1"
curl          "curl"          "5.2.1"
data.table    "data.table"    "1.15.4"
datasets      "datasets"      "4.3.3"
DBI           "DBI"           "1.2.3"
dbplyr        "dbplyr"        "2.5.0"
desc          "desc"          "1.4.3"
devtools      "devtools"      "2.4.5"
diagram       "diagram"       "1.6.5"
dials         "dials"         "1.3.0"
DiceDesign    "DiceDesign"    "1.10"
diffobj       "diffobj"       "0.3.5"
digest        "digest"        "0.6.37"
doFuture      "doFuture"      "1.0.1"
downlit       "downlit"       "0.4.4"
dplyr         "dplyr"         "1.1.4"
dtplyr        "dtplyr"        "1.3.1"
e1071         "e1071"         "1.7-14"
ellipsis      "ellipsis"      "0.3.2"
evaluate      "evaluate"      "0.24.0"
fansi         "fansi"         "1.0.6"
farver        "farver"        "2.1.2"
fastmap       "fastmap"       "1.2.0"
fontawesome   "fontawesome"   "0.5.2"
forcats       "forcats"       "1.0.0"
foreach       "foreach"       "1.5.2"
forecast      "forecast"      "8.23.0"
fracdiff      "fracdiff"      "1.5-3"
fs            "fs"            "1.6.4"
furrr         "furrr"         "0.3.1"
future        "future"        "1.34.0"
future.apply  "future.apply"  "1.11.2"
gargle        "gargle"        "1.5.2"
generics      "generics"      "0.1.3"
gert          "gert"          "2.1.1"
ggplot2       "ggplot2"       "3.5.1"
gh            "gh"            "1.4.1"
gitcreds      "gitcreds"      "0.1.2"
globals       "globals"       "0.16.3"
glue          "glue"          "1.7.0"
googledrive   "googledrive"   "2.1.1"
googlesheets4 "googlesheets4" "1.1.1"
gower         "gower"         "1.0.1"
GPfit         "GPfit"         "1.0-8"
graphics      "graphics"      "4.3.3"
grDevices     "grDevices"     "4.3.3"
grid          "grid"          "4.3.3"
gtable        "gtable"        "0.3.5"
hardhat       "hardhat"       "1.4.0"
haven         "haven"         "2.5.4"
hexbin        "hexbin"        "1.28.3"
highr         "highr"         "0.11"
hms           "hms"           "1.1.3"
htmltools     "htmltools"     "0.5.8.1"
htmlwidgets   "htmlwidgets"   "1.6.4"
httpuv        "httpuv"        "1.6.15"
httr          "httr"          "1.4.7"
httr2         "httr2"         "1.0.3"
ids           "ids"           "1.0.1"
infer         "infer"         "1.0.7"
ini           "ini"           "0.3.1"
ipred         "ipred"         "0.9-15"
IRdisplay     "IRdisplay"     "1.1"
IRkernel      "IRkernel"      "1.3.2"
isoband       "isoband"       "0.2.7"
iterators     "iterators"     "1.0.14"
jquerylib     "jquerylib"     "0.1.4"
jsonlite      "jsonlite"      "1.8.8"
KernSmooth    "KernSmooth"    "2.23-24"
knitr         "knitr"         "1.48"
labeling      "labeling"      "0.4.3"
later         "later"         "1.3.2"
lattice       "lattice"       "0.22-6"
lava          "lava"          "1.8.0"
lhs           "lhs"           "1.2.0"
lifecycle     "lifecycle"     "1.0.4"
listenv       "listenv"       "0.9.1"
lmtest        "lmtest"        "0.9-40"
lubridate     "lubridate"     "1.9.3"
magrittr      "magrittr"      "2.0.3"
MASS          "MASS"          "7.3-60.0.1"
Matrix        "Matrix"        "1.6-5"
memoise       "memoise"       "2.0.1"
methods       "methods"       "4.3.3"
mgcv          "mgcv"          "1.9-1"
mime          "mime"          "0.12"
miniUI        "miniUI"        "0.1.1.1"
modeldata     "modeldata"     "1.4.0"
modelenv      "modelenv"      "0.1.1"
ModelMetrics  "ModelMetrics"  "1.2.2.2"
modelr        "modelr"        "0.1.11"
munsell       "munsell"       "0.5.1"
nlme          "nlme"          "3.1-165"
nnet          "nnet"          "7.3-19"
numDeriv      "numDeriv"      "2016.8-1.1"
nycflights13  "nycflights13"  "1.0.2"
openssl       "openssl"       "2.2.1"
parallel      "parallel"      "4.3.3"
parallelly    "parallelly"    "1.38.0"
parsnip       "parsnip"       "1.2.1"
patchwork     "patchwork"     "1.2.0"
pbdZMQ        "pbdZMQ"        "0.3-11"
pillar        "pillar"        "1.9.0"
pkgbuild      "pkgbuild"      "1.4.4"
pkgconfig     "pkgconfig"     "2.0.3"
pkgdown       "pkgdown"       "2.1.0"
pkgload       "pkgload"       "1.4.0"
plogr         "plogr"         "0.2.0"
plyr          "plyr"          "1.8.9"
praise        "praise"        "1.0.0"
prettyunits   "prettyunits"   "1.2.0"
pROC          "pROC"          "1.18.5"
processx      "processx"      "3.8.4"
prodlim       "prodlim"       "2024.06.25"
profvis       "profvis"       "0.3.8"
progress      "progress"      "1.2.3"
progressr     "progressr"     "0.14.0"
promises      "promises"      "1.3.0"
proxy         "proxy"         "0.4-27"
ps            "ps"            "1.7.7"
purrr         "purrr"         "1.0.2"
quadprog      "quadprog"      "1.5-8"
quantmod      "quantmod"      "0.4.26"
R6            "R6"            "2.5.1"
ragg          "ragg"          "1.3.2"
randomForest  "randomForest"  "4.7-1.1"
rappdirs      "rappdirs"      "0.3.3"
rcmdcheck     "rcmdcheck"     "1.4.0"
RColorBrewer  "RColorBrewer"  "1.1-3"
Rcpp          "Rcpp"          "1.0.13"
RcppArmadillo "RcppArmadillo" "14.0.0-1"
RCurl         "RCurl"         "1.98-1.16"
readr         "readr"         "2.1.5"
readxl        "readxl"        "1.4.3"
recipes       "recipes"       "1.1.0"
rematch       "rematch"       "2.0.0"
rematch2      "rematch2"      "2.1.2"
remotes       "remotes"       "2.5.0"
repr          "repr"          "1.1.7"
reprex        "reprex"        "2.1.1"
reshape2      "reshape2"      "1.4.4"
rlang         "rlang"         "1.1.4"
rmarkdown     "rmarkdown"     "2.28"
RODBC         "RODBC"         "1.3-23"
roxygen2      "roxygen2"      "7.3.2"
rpart         "rpart"         "4.1.23"
rprojroot     "rprojroot"     "2.0.4"
rsample       "rsample"       "1.2.1"
RSQLite       "RSQLite"       "2.3.7"
rstudioapi    "rstudioapi"    "0.16.0"
rversions     "rversions"     "2.1.2"
rvest         "rvest"         "1.0.4"
sass          "sass"          "0.4.9"
scales        "scales"        "1.3.0"
selectr       "selectr"       "0.4-2"
sessioninfo   "sessioninfo"   "1.2.2"
sfd           "sfd"           "0.1.0"
shape         "shape"         "1.4.6.1"
shiny         "shiny"         "1.9.1"
slider        "slider"        "0.3.1"
sourcetools   "sourcetools"   "0.1.7-1"
splines       "splines"       "4.3.3"
SQUAREM       "SQUAREM"       "2021.1"
stats         "stats"         "4.3.3"
stats4        "stats4"        "4.3.3"
stringi       "stringi"       "1.8.4"
stringr       "stringr"       "1.5.1"
survival      "survival"      "3.7-0"
sys           "sys"           "3.4.2"
systemfonts   "systemfonts"   "1.1.0"
tcltk         "tcltk"         "4.3.3"
testthat      "testthat"      "3.2.1.1"
textshaping   "textshaping"   "0.4.0"
tibble        "tibble"        "3.2.1"
tidymodels    "tidymodels"    "1.2.0"
tidyr         "tidyr"         "1.3.1"
tidyselect    "tidyselect"    "1.2.1"
tidyverse     "tidyverse"     "2.0.0"
timechange    "timechange"    "0.3.0"
timeDate      "timeDate"      "4032.109"
tinytex       "tinytex"       "0.52"
tools         "tools"         "4.3.3"
tseries       "tseries"       "0.10-57"
TTR           "TTR"           "0.24.4"
tune          "tune"          "1.2.1"
tzdb          "tzdb"          "0.4.0"
urca          "urca"          "1.3-4"
urlchecker    "urlchecker"    "1.0.1"
usethis       "usethis"       "3.0.0"
utf8          "utf8"          "1.2.4"
utils         "utils"         "4.3.3"
uuid          "uuid"          "1.2-1"
vctrs         "vctrs"         "0.6.5"
viridisLite   "viridisLite"   "0.4.2"
vroom         "vroom"         "1.6.5"
waldo         "waldo"         "0.5.3"
warp          "warp"          "0.2.1"
whisker       "whisker"       "0.4.1"
withr         "withr"         "3.0.1"
workflows     "workflows"     "1.1.4"
workflowsets  "workflowsets"  "1.1.0"
xfun          "xfun"          "0.47"
xml2          "xml2"          "1.3.6"
xopen         "xopen"         "1.0.1"
xtable        "xtable"        "1.8-4"
xts           "xts"           "0.14.0"
yaml          "yaml"          "2.3.10"
yardstick     "yardstick"     "1.3.1"
zip           "zip"           "2.3.1"
zoo           "zoo"           "1.8-12"
>
>
```

## Julia Packages

`julia -E 'using InteractiveUtils; versioninfo()'`:

```text
Julia Version 1.10.5
Commit 6f3fdf7b362 (2024-08-27 14:19 UTC)
Build Info:
  Official https://julialang.org/ release
Platform Info:
  OS: Linux (x86_64-linux-gnu)
  CPU: 4 × AMD EPYC 7763 64-Core Processor
  WORD_SIZE: 64
  LIBM: libopenlibm
  LLVM: libLLVM-15.0.7 (ORCJIT, znver3)
Threads: 1 default, 0 interactive, 1 GC (on 4 virtual cores)
Environment:
  JULIA_DEPOT_PATH = /opt/julia
  JULIA_PKGDIR = /opt/julia
nothing
```

`julia -E 'import Pkg; Pkg.status()'`:

```text
Status `/opt/julia/environments/v1.10/Project.toml`
  [f67ccb44] HDF5 v0.17.2
  [7073ff75] IJulia v1.25.0
  [c3e4b0f8] Pluto v0.19.46
nothing
```
