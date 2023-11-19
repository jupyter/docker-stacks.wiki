# Build manifest for image: r-notebook:bceaead5d288

## Build Info

- Build timestamp: 2023-10-17T13:10:06Z
- Docker image: jupyter/r-notebook:bceaead5d288
- Docker image size: 2.8GB
- Git commit SHA: [bceaead5d288faf8b6da09d94829041b62bf34e4](https://github.com/jupyter/docker-stacks/commit/bceaead5d288faf8b6da09d94829041b62bf34e4)
- Git commit message:
```
Migrate start-notebook & start-singleuser to python (#2006)

* Migrate start-notebook.sh to bash

Based on

> Stop using bash, haha 👍

from https://github.com/jupyter/docker-stacks/issues/1532.

If there's more apetite for this, I'll try to migrate
`start.sh` and `start-singleuser.sh` as well - I think they should
all be merged together. We can remove the `.sh` suffixes for
accuracy, and keep symlinks in so old config still works. Since
the shebang is what is used to launch the correct interpreter,
the `.sh` doesn't matter.

Will help fix https://github.com/jupyter/docker-stacks/issues/1532,
as I believe all those things are going to be easier to do from
python than bash

* Rename start-notebook.sh to start-notebook

* Cleanup start-notebook a little

* Fix typo

* Migrate start-singleuser as well

* Remove unused import

* Run symlink commands as root

* Combine repetitive RUN commands

* Remove multiple args to env

-u can not be set by shebang, we must set the env var
instead

* Fix conditional inversion

Co-authored-by: Ayaz Salikhov <mathbunnyru@users.noreply.github.com>

* Fix how start-singleuser is exec'd

* Actually call jupyterhub-singleuser in start-singleuser

* Pass through any additional args we get

* Put .py suffix on the start-* scripts

* Add .sh shims for the start-* scripts

* Document start-notebook.sh and start-singleuser.sh

* Partially test start-notebook.sh

* Reflow warning docs

Co-authored-by: Ayaz Salikhov <mathbunnyru@users.noreply.github.com>

---------

Co-authored-by: Ayaz Salikhov <mathbunnyru@users.noreply.github.com>
```

## Python Packages

```
Python 3.11.6
```

```

          mamba version : 1.5.2
     active environment : None
       user config file : /home/jovyan/.condarc
 populated config files : /opt/conda/.condarc
          conda version : 23.9.0
    conda-build version : not installed
         python version : 3.11.6.final.0
       virtual packages : __archspec=1=x86_64
                          __glibc=2.35=0
                          __linux=6.2.0=0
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
             user-agent : conda/23.9.0 requests/2.31.0 CPython/3.11.6 Linux/6.2.0-1012-azure ubuntu/22.04.3 glibc/2.35
                UID:GID : 1000:100
             netrc file : None
           offline mode : False
```

```
# packages in environment at /opt/conda:
#
# Name                    Version                   Build  Channel
_libgcc_mutex             0.1                 conda_forge    conda-forge
_openmp_mutex             4.5                       2_gnu    conda-forge
_r-mutex                  1.0.1               anacondar_1    conda-forge
alembic                   1.12.0             pyhd8ed1ab_0    conda-forge
anyio                     4.0.0              pyhd8ed1ab_0    conda-forge
argon2-cffi               23.1.0             pyhd8ed1ab_0    conda-forge
argon2-cffi-bindings      21.2.0          py311h459d7ec_4    conda-forge
arrow                     1.3.0              pyhd8ed1ab_0    conda-forge
asttokens                 2.4.0              pyhd8ed1ab_0    conda-forge
async-lru                 2.0.4              pyhd8ed1ab_0    conda-forge
async_generator           1.10                       py_0    conda-forge
attrs                     23.1.0             pyh71513ae_1    conda-forge
babel                     2.13.0             pyhd8ed1ab_0    conda-forge
backcall                  0.2.0              pyh9f0ad1d_0    conda-forge
backports                 1.0                pyhd8ed1ab_3    conda-forge
backports.functools_lru_cache 1.6.5              pyhd8ed1ab_0    conda-forge
beautifulsoup4            4.12.2             pyha770c72_0    conda-forge
binutils_impl_linux-64    2.40                 hf600244_0    conda-forge
bleach                    6.1.0              pyhd8ed1ab_0    conda-forge
blinker                   1.6.3              pyhd8ed1ab_0    conda-forge
boltons                   23.0.0             pyhd8ed1ab_0    conda-forge
brotli-python             1.1.0           py311hb755f60_1    conda-forge
bwidget                   1.9.14               ha770c72_1    conda-forge
bzip2                     1.0.8                h7f98852_4    conda-forge
c-ares                    1.20.1               hd590300_0    conda-forge
ca-certificates           2023.7.22            hbcca054_0    conda-forge
cached-property           1.5.2                hd8ed1ab_1    conda-forge
cached_property           1.5.2              pyha770c72_1    conda-forge
cairo                     1.18.0               h3faef2a_0    conda-forge
certifi                   2023.7.22          pyhd8ed1ab_0    conda-forge
certipy                   0.1.3                      py_0    conda-forge
cffi                      1.16.0          py311hb3a22ac_0    conda-forge
charset-normalizer        3.3.0              pyhd8ed1ab_0    conda-forge
colorama                  0.4.6              pyhd8ed1ab_0    conda-forge
comm                      0.1.4              pyhd8ed1ab_0    conda-forge
conda                     23.9.0          py311h38be061_0    conda-forge
conda-package-handling    2.2.0              pyh38be061_0    conda-forge
conda-package-streaming   0.9.0              pyhd8ed1ab_0    conda-forge
configurable-http-proxy   4.5.6                h92b4e83_1    conda-forge
cryptography              41.0.4          py311h63ff55d_0    conda-forge
curl                      8.4.0                hca28451_0    conda-forge
debugpy                   1.8.0           py311hb755f60_1    conda-forge
decorator                 5.1.1              pyhd8ed1ab_0    conda-forge
defusedxml                0.7.1              pyhd8ed1ab_0    conda-forge
entrypoints               0.4                pyhd8ed1ab_0    conda-forge
exceptiongroup            1.1.3              pyhd8ed1ab_0    conda-forge
executing                 1.2.0              pyhd8ed1ab_0    conda-forge
expat                     2.5.0                hcb278e6_1    conda-forge
fmt                       10.1.1               h00ab1b0_0    conda-forge
font-ttf-dejavu-sans-mono 2.37                 hab24e00_0    conda-forge
font-ttf-inconsolata      3.000                h77eed37_0    conda-forge
font-ttf-source-code-pro  2.038                h77eed37_0    conda-forge
font-ttf-ubuntu           0.83                 hab24e00_0    conda-forge
fontconfig                2.14.2               h14ed4e7_0    conda-forge
fonts-conda-ecosystem     1                             0    conda-forge
fonts-conda-forge         1                             0    conda-forge
fqdn                      1.5.1              pyhd8ed1ab_0    conda-forge
freetype                  2.12.1               h267a509_2    conda-forge
fribidi                   1.0.10               h36c2ea0_0    conda-forge
gcc_impl_linux-64         13.2.0               h338b0a0_2    conda-forge
gettext                   0.21.1               h27087fc_0    conda-forge
gfortran_impl_linux-64    13.2.0               h76e1118_2    conda-forge
gmp                       6.2.1                h58526e2_0    conda-forge
graphite2                 1.3.13            h58526e2_1001    conda-forge
greenlet                  3.0.0           py311hb755f60_1    conda-forge
gxx_impl_linux-64         13.2.0               h338b0a0_2    conda-forge
harfbuzz                  8.2.1                h3d44ed6_0    conda-forge
icu                       73.2                 h59595ed_0    conda-forge
idna                      3.4                pyhd8ed1ab_0    conda-forge
importlib-metadata        6.8.0              pyha770c72_0    conda-forge
importlib_metadata        6.8.0                hd8ed1ab_0    conda-forge
importlib_resources       6.1.0              pyhd8ed1ab_0    conda-forge
ipykernel                 6.25.2             pyh2140261_0    conda-forge
ipython                   8.16.1             pyh0d859eb_0    conda-forge
ipython_genutils          0.2.0                      py_1    conda-forge
isoduration               20.11.0            pyhd8ed1ab_0    conda-forge
jedi                      0.19.1             pyhd8ed1ab_0    conda-forge
jinja2                    3.1.2              pyhd8ed1ab_1    conda-forge
json5                     0.9.14             pyhd8ed1ab_0    conda-forge
jsonpatch                 1.33               pyhd8ed1ab_0    conda-forge
jsonpointer               2.4             py311h38be061_3    conda-forge
jsonschema                4.19.1             pyhd8ed1ab_0    conda-forge
jsonschema-specifications 2023.7.1           pyhd8ed1ab_0    conda-forge
jsonschema-with-format-nongpl 4.19.1             pyhd8ed1ab_0    conda-forge
jupyter-lsp               2.2.0              pyhd8ed1ab_0    conda-forge
jupyter_client            8.4.0              pyhd8ed1ab_0    conda-forge
jupyter_core              5.4.0           py311h38be061_0    conda-forge
jupyter_events            0.8.0              pyhd8ed1ab_0    conda-forge
jupyter_server            2.8.0              pyhd8ed1ab_0    conda-forge
jupyter_server_terminals  0.4.4              pyhd8ed1ab_1    conda-forge
jupyter_telemetry         0.1.0              pyhd8ed1ab_1    conda-forge
jupyterhub                4.0.2              pyh31011fe_0    conda-forge
jupyterhub-base           4.0.2              pyh31011fe_0    conda-forge
jupyterlab                4.0.7              pyhd8ed1ab_0    conda-forge
jupyterlab_pygments       0.2.2              pyhd8ed1ab_0    conda-forge
jupyterlab_server         2.25.0             pyhd8ed1ab_0    conda-forge
kernel-headers_linux-64   2.6.32              he073ed8_16    conda-forge
keyutils                  1.6.1                h166bdaf_0    conda-forge
krb5                      1.21.2               h659d440_0    conda-forge
ld_impl_linux-64          2.40                 h41732ed_0    conda-forge
lerc                      4.0.0                h27087fc_0    conda-forge
libarchive                3.7.2                h039dbb9_0    conda-forge
libblas                   3.9.0           19_linux64_openblas    conda-forge
libcurl                   8.4.0                hca28451_0    conda-forge
libdeflate                1.19                 hd590300_0    conda-forge
libedit                   3.1.20191231         he28a2e2_2    conda-forge
libev                     4.33                 h516909a_1    conda-forge
libexpat                  2.5.0                hcb278e6_1    conda-forge
libffi                    3.4.2                h7f98852_5    conda-forge
libgcc-devel_linux-64     13.2.0               ha9c7c90_2    conda-forge
libgcc-ng                 13.2.0               h807b86a_2    conda-forge
libgfortran-ng            13.2.0               h69a702a_2    conda-forge
libgfortran5              13.2.0               ha4646dd_2    conda-forge
libgit2                   1.7.1                hca3a8ce_0    conda-forge
libglib                   2.78.0               hebfc3b9_0    conda-forge
libgomp                   13.2.0               h807b86a_2    conda-forge
libiconv                  1.17                 h166bdaf_0    conda-forge
libjpeg-turbo             3.0.0                hd590300_1    conda-forge
liblapack                 3.9.0           19_linux64_openblas    conda-forge
libmamba                  1.5.2                had39da4_0    conda-forge
libmambapy                1.5.2           py311hf2555c7_0    conda-forge
libnghttp2                1.52.0               h61bc06f_0    conda-forge
libnsl                    2.0.1                hd590300_0    conda-forge
libopenblas               0.3.24          pthreads_h413a1c8_0    conda-forge
libpng                    1.6.39               h753d276_0    conda-forge
libsanitizer              13.2.0               h7e041cc_2    conda-forge
libsodium                 1.0.18               h36c2ea0_1    conda-forge
libsolv                   0.7.25               hfc55251_0    conda-forge
libsqlite                 3.43.2               h2797004_0    conda-forge
libssh2                   1.11.0               h0841786_0    conda-forge
libstdcxx-devel_linux-64  13.2.0               ha9c7c90_2    conda-forge
libstdcxx-ng              13.2.0               h7e041cc_2    conda-forge
libtiff                   4.6.0                ha9c0a0a_2    conda-forge
libuuid                   2.38.1               h0b41bf4_0    conda-forge
libuv                     1.46.0               hd590300_0    conda-forge
libwebp-base              1.3.2                hd590300_0    conda-forge
libxcb                    1.15                 h0b41bf4_0    conda-forge
libxml2                   2.11.5               h232c23b_1    conda-forge
libzlib                   1.2.13               hd590300_5    conda-forge
lz4-c                     1.9.4                hcb278e6_0    conda-forge
lzo                       2.10              h516909a_1000    conda-forge
make                      4.3                  hd18ef5c_1    conda-forge
mako                      1.2.4              pyhd8ed1ab_0    conda-forge
mamba                     1.5.2           py311h3072747_0    conda-forge
markupsafe                2.1.3           py311h459d7ec_1    conda-forge
matplotlib-inline         0.1.6              pyhd8ed1ab_0    conda-forge
mistune                   3.0.1              pyhd8ed1ab_0    conda-forge
nbclassic                 1.0.0              pyhb4ecaf3_1    conda-forge
nbclient                  0.8.0              pyhd8ed1ab_0    conda-forge
nbconvert                 7.9.2              pyhd8ed1ab_0    conda-forge
nbconvert-core            7.9.2              pyhd8ed1ab_0    conda-forge
nbconvert-pandoc          7.9.2              pyhd8ed1ab_0    conda-forge
nbformat                  5.9.2              pyhd8ed1ab_0    conda-forge
ncurses                   6.4                  hcb278e6_0    conda-forge
nest-asyncio              1.5.8              pyhd8ed1ab_0    conda-forge
nodejs                    20.8.1               h1990674_0    conda-forge
notebook                  7.0.5              pyhd8ed1ab_0    conda-forge
notebook-shim             0.2.3              pyhd8ed1ab_0    conda-forge
oauthlib                  3.2.2              pyhd8ed1ab_0    conda-forge
openssl                   3.1.3                hd590300_0    conda-forge
overrides                 7.4.0              pyhd8ed1ab_0    conda-forge
packaging                 23.2               pyhd8ed1ab_0    conda-forge
pamela                    1.1.0              pyh1a96a4e_0    conda-forge
pandoc                    3.1.3                h32600fe_0    conda-forge
pandocfilters             1.5.0              pyhd8ed1ab_0    conda-forge
pango                     1.50.14              ha41ecd1_2    conda-forge
parso                     0.8.3              pyhd8ed1ab_0    conda-forge
pcre2                     10.40                hc3806b6_0    conda-forge
pexpect                   4.8.0              pyh1a96a4e_2    conda-forge
pickleshare               0.7.5                   py_1003    conda-forge
pip                       23.3               pyhd8ed1ab_0    conda-forge
pixman                    0.42.2               h59595ed_0    conda-forge
pkgutil-resolve-name      1.3.10             pyhd8ed1ab_1    conda-forge
platformdirs              3.11.0             pyhd8ed1ab_0    conda-forge
pluggy                    1.3.0              pyhd8ed1ab_0    conda-forge
prometheus_client         0.17.1             pyhd8ed1ab_0    conda-forge
prompt-toolkit            3.0.39             pyha770c72_0    conda-forge
prompt_toolkit            3.0.39               hd8ed1ab_0    conda-forge
psutil                    5.9.5           py311h459d7ec_1    conda-forge
pthread-stubs             0.4               h36c2ea0_1001    conda-forge
ptyprocess                0.7.0              pyhd3deb0d_0    conda-forge
pure_eval                 0.2.2              pyhd8ed1ab_0    conda-forge
pybind11-abi              4                    hd8ed1ab_3    conda-forge
pycosat                   0.6.6           py311h459d7ec_0    conda-forge
pycparser                 2.21               pyhd8ed1ab_0    conda-forge
pycurl                    7.45.1          py311hae980a4_3    conda-forge
pygments                  2.16.1             pyhd8ed1ab_0    conda-forge
pyjwt                     2.8.0              pyhd8ed1ab_0    conda-forge
pyopenssl                 23.2.0             pyhd8ed1ab_1    conda-forge
pysocks                   1.7.1              pyha2e5f31_6    conda-forge
python                    3.11.6          hab00c5b_0_cpython    conda-forge
python-dateutil           2.8.2              pyhd8ed1ab_0    conda-forge
python-fastjsonschema     2.18.1             pyhd8ed1ab_0    conda-forge
python-json-logger        2.0.7              pyhd8ed1ab_0    conda-forge
python_abi                3.11                    4_cp311    conda-forge
pytz                      2023.3.post1       pyhd8ed1ab_0    conda-forge
pyyaml                    6.0.1           py311h459d7ec_1    conda-forge
pyzmq                     25.1.1          py311h75c88c4_1    conda-forge
r-askpass                 1.2.0             r43h57805ef_0    conda-forge
r-assertthat              0.2.1             r43hc72bb7e_4    conda-forge
r-backports               1.4.1             r43h57805ef_2    conda-forge
r-base                    4.3.1                h93585b2_6    conda-forge
r-base64enc               0.1_3           r43h57805ef_1006    conda-forge
r-bit                     4.0.5             r43h57805ef_1    conda-forge
r-bit64                   4.0.5             r43h57805ef_2    conda-forge
r-bitops                  1.0_7             r43h57805ef_2    conda-forge
r-blob                    1.2.4             r43hc72bb7e_1    conda-forge
r-brew                    1.0_8             r43hc72bb7e_2    conda-forge
r-brio                    1.1.3             r43h57805ef_2    conda-forge
r-broom                   1.0.5             r43hc72bb7e_1    conda-forge
r-bslib                   0.5.1             r43hc72bb7e_0    conda-forge
r-cachem                  1.0.8             r43h57805ef_1    conda-forge
r-callr                   3.7.3             r43hc72bb7e_1    conda-forge
r-caret                   6.0_94            r43h57805ef_1    conda-forge
r-cellranger              1.1.0           r43hc72bb7e_1006    conda-forge
r-class                   7.3_22            r43h57805ef_1    conda-forge
r-cli                     3.6.1             r43ha503ecb_1    conda-forge
r-clipr                   0.8.0             r43hc72bb7e_2    conda-forge
r-clock                   0.7.0             r43ha503ecb_1    conda-forge
r-codetools               0.2_19            r43hc72bb7e_1    conda-forge
r-colorspace              2.1_0             r43h57805ef_1    conda-forge
r-commonmark              1.9.0             r43h57805ef_1    conda-forge
r-conflicted              1.2.0             r43h785f33e_1    conda-forge
r-cpp11                   0.4.6             r43hc72bb7e_0    conda-forge
r-crayon                  1.5.2             r43hc72bb7e_2    conda-forge
r-credentials             2.0.1             r43hc72bb7e_0    conda-forge
r-curl                    5.1.0             r43hf9611b0_0    conda-forge
r-data.table              1.14.8            r43h029312a_2    conda-forge
r-dbi                     1.1.3             r43hc72bb7e_2    conda-forge
r-dbplyr                  2.3.4             r43hc72bb7e_0    conda-forge
r-desc                    1.4.2             r43hc72bb7e_2    conda-forge
r-devtools                2.4.5             r43hc72bb7e_2    conda-forge
r-diagram                 1.6.5             r43ha770c72_2    conda-forge
r-dials                   1.2.0             r43hc72bb7e_1    conda-forge
r-dicedesign              1.9               r43h57805ef_2    conda-forge
r-diffobj                 0.3.5             r43h57805ef_2    conda-forge
r-digest                  0.6.33            r43ha503ecb_0    conda-forge
r-downlit                 0.4.3             r43hc72bb7e_0    conda-forge
r-dplyr                   1.1.3             r43ha503ecb_0    conda-forge
r-dtplyr                  1.3.1             r43hc72bb7e_1    conda-forge
r-e1071                   1.7_13            r43ha503ecb_1    conda-forge
r-ellipsis                0.3.2             r43h57805ef_2    conda-forge
r-evaluate                0.22              r43hc72bb7e_0    conda-forge
r-fansi                   1.0.5             r43h57805ef_0    conda-forge
r-farver                  2.1.1             r43ha503ecb_2    conda-forge
r-fastmap                 1.1.1             r43ha503ecb_1    conda-forge
r-fontawesome             0.5.2             r43hc72bb7e_0    conda-forge
r-forcats                 1.0.0             r43hc72bb7e_1    conda-forge
r-foreach                 1.5.2             r43hc72bb7e_2    conda-forge
r-forecast                8.21.1            r43h7ce84a7_0    conda-forge
r-fracdiff                1.5_2             r43h1df0287_1    conda-forge
r-fs                      1.6.3             r43ha503ecb_0    conda-forge
r-furrr                   0.3.1             r43hc72bb7e_2    conda-forge
r-future                  1.33.0            r43hc72bb7e_0    conda-forge
r-future.apply            1.11.0            r43hc72bb7e_1    conda-forge
r-gargle                  1.5.2             r43h785f33e_0    conda-forge
r-generics                0.1.3             r43hc72bb7e_2    conda-forge
r-gert                    2.0.0             r43hc25a090_0    conda-forge
r-ggplot2                 3.4.4             r43hc72bb7e_0    conda-forge
r-gh                      1.4.0             r43hc72bb7e_1    conda-forge
r-gitcreds                0.1.2             r43hc72bb7e_2    conda-forge
r-globals                 0.16.2            r43hc72bb7e_1    conda-forge
r-glue                    1.6.2             r43h57805ef_2    conda-forge
r-googledrive             2.1.1             r43hc72bb7e_1    conda-forge
r-googlesheets4           1.1.1             r43h785f33e_1    conda-forge
r-gower                   1.0.1             r43h57805ef_1    conda-forge
r-gpfit                   1.0_8             r43hc72bb7e_3    conda-forge
r-gtable                  0.3.4             r43hc72bb7e_0    conda-forge
r-hardhat                 1.3.0             r43hc72bb7e_1    conda-forge
r-haven                   2.5.3             r43ha503ecb_0    conda-forge
r-hexbin                  1.28.3            r43h61816a4_1    conda-forge
r-highr                   0.10              r43hc72bb7e_1    conda-forge
r-hms                     1.1.3             r43hc72bb7e_1    conda-forge
r-htmltools               0.5.6.1           r43ha503ecb_0    conda-forge
r-htmlwidgets             1.6.2             r43hc72bb7e_1    conda-forge
r-httpuv                  1.6.11            r43ha503ecb_1    conda-forge
r-httr                    1.4.7             r43hc72bb7e_0    conda-forge
r-httr2                   0.2.3             r43hc72bb7e_1    conda-forge
r-ids                     1.0.1             r43hc72bb7e_3    conda-forge
r-infer                   1.0.5             r43hc72bb7e_0    conda-forge
r-ini                     0.3.1           r43hc72bb7e_1005    conda-forge
r-ipred                   0.9_14            r43h57805ef_1    conda-forge
r-irdisplay               1.1               r43hd8ed1ab_2    conda-forge
r-irkernel                1.3.2             r43h785f33e_1    conda-forge
r-isoband                 0.2.7             r43ha503ecb_2    conda-forge
r-iterators               1.0.14            r43hc72bb7e_2    conda-forge
r-jquerylib               0.1.4             r43hc72bb7e_2    conda-forge
r-jsonlite                1.8.7             r43h57805ef_0    conda-forge
r-kernsmooth              2.23_22           r43h13b3f57_0    conda-forge
r-knitr                   1.44              r43hc72bb7e_0    conda-forge
r-labeling                0.4.3             r43hc72bb7e_0    conda-forge
r-later                   1.3.1             r43ha503ecb_1    conda-forge
r-lattice                 0.21_9            r43h57805ef_0    conda-forge
r-lava                    1.7.2.1           r43hc72bb7e_1    conda-forge
r-lhs                     1.1.6             r43ha503ecb_1    conda-forge
r-lifecycle               1.0.3             r43hc72bb7e_2    conda-forge
r-listenv                 0.9.0             r43hc72bb7e_1    conda-forge
r-lmtest                  0.9_40            r43h61816a4_2    conda-forge
r-lubridate               1.9.3             r43h57805ef_0    conda-forge
r-magrittr                2.0.3             r43h57805ef_2    conda-forge
r-mass                    7.3_60            r43h57805ef_1    conda-forge
r-matrix                  1.6_1.1           r43h316c678_0    conda-forge
r-memoise                 2.0.1             r43hc72bb7e_2    conda-forge
r-mgcv                    1.9_0             r43h316c678_0    conda-forge
r-mime                    0.12              r43h57805ef_2    conda-forge
r-miniui                  0.1.1.1         r43hc72bb7e_1004    conda-forge
r-modeldata               1.2.0             r43hc72bb7e_0    conda-forge
r-modelenv                0.1.1             r43hc72bb7e_1    conda-forge
r-modelmetrics            1.2.2.2           r43ha503ecb_3    conda-forge
r-modelr                  0.1.11            r43hc72bb7e_1    conda-forge
r-munsell                 0.5.0           r43hc72bb7e_1006    conda-forge
r-nlme                    3.1_163           r43h61816a4_0    conda-forge
r-nnet                    7.3_19            r43h57805ef_1    conda-forge
r-numderiv                2016.8_1.1        r43hc72bb7e_5    conda-forge
r-nycflights13            1.0.2             r43hc72bb7e_2    conda-forge
r-openssl                 2.1.1             r43hb353fa6_0    conda-forge
r-parallelly              1.36.0            r43hc72bb7e_1    conda-forge
r-parsnip                 1.1.1             r43hc72bb7e_0    conda-forge
r-patchwork               1.1.3             r43hc72bb7e_0    conda-forge
r-pbdzmq                  0.3_10            r43ha81a24b_0    conda-forge
r-pillar                  1.9.0             r43hc72bb7e_1    conda-forge
r-pkgbuild                1.4.2             r43hc72bb7e_0    conda-forge
r-pkgconfig               2.0.3             r43hc72bb7e_3    conda-forge
r-pkgdown                 2.0.7             r43hc72bb7e_1    conda-forge
r-pkgload                 1.3.3             r43hc72bb7e_0    conda-forge
r-plogr                   0.2.0           r43hc72bb7e_1005    conda-forge
r-plyr                    1.8.9             r43ha503ecb_0    conda-forge
r-praise                  1.0.0           r43hc72bb7e_1007    conda-forge
r-prettyunits             1.2.0             r43hc72bb7e_0    conda-forge
r-proc                    1.18.4            r43ha503ecb_0    conda-forge
r-processx                3.8.2             r43h57805ef_0    conda-forge
r-prodlim                 2023.08.28        r43ha503ecb_0    conda-forge
r-profvis                 0.3.8             r43h57805ef_3    conda-forge
r-progress                1.2.2             r43hc72bb7e_4    conda-forge
r-progressr               0.14.0            r43hc72bb7e_0    conda-forge
r-promises                1.2.1             r43ha503ecb_0    conda-forge
r-proxy                   0.4_27            r43h57805ef_2    conda-forge
r-ps                      1.7.5             r43h57805ef_1    conda-forge
r-purrr                   1.0.2             r43h57805ef_0    conda-forge
r-quadprog                1.5_8             r43h13b3f57_5    conda-forge
r-quantmod                0.4.25            r43hc72bb7e_0    conda-forge
r-r6                      2.5.1             r43hc72bb7e_2    conda-forge
r-ragg                    1.2.6             r43h73ae6e3_0    conda-forge
r-randomforest            4.7_1.1           r43h61816a4_2    conda-forge
r-rappdirs                0.3.3             r43h57805ef_2    conda-forge
r-rcmdcheck               1.4.0             r43h785f33e_2    conda-forge
r-rcolorbrewer            1.1_3             r43h785f33e_2    conda-forge
r-rcpp                    1.0.11            r43h7df8631_0    conda-forge
r-rcpparmadillo           0.12.6.4.0        r43h08d816e_0    conda-forge
r-rcurl                   1.98_1.12         r43hf9611b0_3    conda-forge
r-readr                   2.1.4             r43ha503ecb_1    conda-forge
r-readxl                  1.4.3             r43ha5c9fba_0    conda-forge
r-recipes                 1.0.8             r43hc72bb7e_0    conda-forge
r-rematch                 2.0.0             r43hc72bb7e_0    conda-forge
r-rematch2                2.1.2             r43hc72bb7e_3    conda-forge
r-remotes                 2.4.2.1           r43hc72bb7e_0    conda-forge
r-repr                    1.1.6             r43h785f33e_1    conda-forge
r-reprex                  2.0.2             r43hc72bb7e_2    conda-forge
r-reshape2                1.4.4             r43ha503ecb_3    conda-forge
r-rlang                   1.1.1             r43ha503ecb_1    conda-forge
r-rmarkdown               2.25              r43hc72bb7e_0    conda-forge
r-rodbc                   1.3_21            r43h57805ef_0    conda-forge
r-roxygen2                7.2.3             r43ha503ecb_1    conda-forge
r-rpart                   4.1.21            r43h57805ef_0    conda-forge
r-rprojroot               2.0.3             r43hc72bb7e_0    conda-forge
r-rsample                 1.2.0             r43hc72bb7e_0    conda-forge
r-rsqlite                 2.3.1             r43ha503ecb_1    conda-forge
r-rstudioapi              0.15.0            r43hc72bb7e_0    conda-forge
r-rversions               2.1.2             r43hc72bb7e_2    conda-forge
r-rvest                   1.0.3             r43hc72bb7e_2    conda-forge
r-sass                    0.4.7             r43ha503ecb_0    conda-forge
r-scales                  1.2.1             r43hc72bb7e_2    conda-forge
r-selectr                 0.4_2             r43hc72bb7e_3    conda-forge
r-sessioninfo             1.2.2             r43hc72bb7e_2    conda-forge
r-shape                   1.4.6             r43ha770c72_2    conda-forge
r-shiny                   1.7.5.1           r43h785f33e_0    conda-forge
r-slider                  0.3.1             r43ha503ecb_0    conda-forge
r-sourcetools             0.1.7_1           r43ha503ecb_1    conda-forge
r-squarem                 2021.1            r43hc72bb7e_2    conda-forge
r-stringi                 1.7.12            r43h9facbd6_3    conda-forge
r-stringr                 1.5.0             r43h785f33e_1    conda-forge
r-survival                3.5_7             r43h57805ef_0    conda-forge
r-sys                     3.4.2             r43h57805ef_1    conda-forge
r-systemfonts             1.0.5             r43haf97adc_0    conda-forge
r-testthat                3.2.0             r43ha503ecb_0    conda-forge
r-textshaping             0.3.7             r43hd87b9d6_0    conda-forge
r-tibble                  3.2.1             r43h57805ef_2    conda-forge
r-tidymodels              1.1.1             r43hc72bb7e_0    conda-forge
r-tidyr                   1.3.0             r43ha503ecb_1    conda-forge
r-tidyselect              1.2.0             r43hc72bb7e_1    conda-forge
r-tidyverse               2.0.0             r43h785f33e_1    conda-forge
r-timechange              0.2.0             r43ha503ecb_1    conda-forge
r-timedate                4022.108          r43hc72bb7e_1    conda-forge
r-tinytex                 0.48              r43hc72bb7e_0    conda-forge
r-tseries                 0.10_54           r43h13b3f57_1    conda-forge
r-ttr                     0.24.3            r43h57805ef_2    conda-forge
r-tune                    1.1.2             r43hc72bb7e_0    conda-forge
r-tzdb                    0.4.0             r43ha503ecb_1    conda-forge
r-urca                    1.3_3             r43h61816a4_1    conda-forge
r-urlchecker              1.0.1             r43hc72bb7e_2    conda-forge
r-usethis                 2.2.2             r43hc72bb7e_0    conda-forge
r-utf8                    1.2.3             r43h57805ef_1    conda-forge
r-uuid                    1.1_1             r43h57805ef_0    conda-forge
r-vctrs                   0.6.4             r43ha503ecb_0    conda-forge
r-viridislite             0.4.2             r43hc72bb7e_1    conda-forge
r-vroom                   1.6.4             r43ha503ecb_0    conda-forge
r-waldo                   0.5.1             r43hc72bb7e_1    conda-forge
r-warp                    0.2.0             r43h57805ef_3    conda-forge
r-whisker                 0.4.1             r43hc72bb7e_1    conda-forge
r-withr                   2.5.1             r43hc72bb7e_0    conda-forge
r-workflows               1.1.3             r43hc72bb7e_1    conda-forge
r-workflowsets            1.0.1             r43hc72bb7e_1    conda-forge
r-xfun                    0.40              r43ha503ecb_0    conda-forge
r-xml2                    1.3.5             r43h1ad5fc0_0    conda-forge
r-xopen                   1.0.0           r43hc72bb7e_1005    conda-forge
r-xtable                  1.8_4             r43hc72bb7e_5    conda-forge
r-xts                     0.13.1            r43h57805ef_1    conda-forge
r-yaml                    2.3.7             r43h57805ef_1    conda-forge
r-yardstick               1.2.0             r43h57805ef_1    conda-forge
r-zip                     2.3.0             r43h57805ef_1    conda-forge
r-zoo                     1.8_12            r43h57805ef_1    conda-forge
readline                  8.2                  h8228510_1    conda-forge
referencing               0.30.2             pyhd8ed1ab_0    conda-forge
reproc                    14.2.4.post0         hd590300_0    conda-forge
reproc-cpp                14.2.4.post0         h59595ed_0    conda-forge
requests                  2.31.0             pyhd8ed1ab_0    conda-forge
rfc3339-validator         0.1.4              pyhd8ed1ab_0    conda-forge
rfc3986-validator         0.1.1              pyh9f0ad1d_0    conda-forge
rpds-py                   0.10.6          py311h46250e7_0    conda-forge
ruamel.yaml               0.17.35         py311h459d7ec_0    conda-forge
ruamel.yaml.clib          0.2.7           py311h459d7ec_2    conda-forge
sed                       4.8                  he412f7d_0    conda-forge
send2trash                1.8.2              pyh41d4057_0    conda-forge
setuptools                68.2.2             pyhd8ed1ab_0    conda-forge
six                       1.16.0             pyh6c4a22f_0    conda-forge
sniffio                   1.3.0              pyhd8ed1ab_0    conda-forge
soupsieve                 2.5                pyhd8ed1ab_1    conda-forge
sqlalchemy                2.0.22          py311h459d7ec_0    conda-forge
stack_data                0.6.2              pyhd8ed1ab_0    conda-forge
sysroot_linux-64          2.12                he073ed8_16    conda-forge
terminado                 0.17.1             pyh41d4057_0    conda-forge
tinycss2                  1.2.1              pyhd8ed1ab_0    conda-forge
tk                        8.6.13               h2797004_0    conda-forge
tktable                   2.10                 h0c5db8f_5    conda-forge
tomli                     2.0.1              pyhd8ed1ab_0    conda-forge
tornado                   6.3.3           py311h459d7ec_1    conda-forge
tqdm                      4.66.1             pyhd8ed1ab_0    conda-forge
traitlets                 5.11.2             pyhd8ed1ab_0    conda-forge
truststore                0.8.0              pyhd8ed1ab_0    conda-forge
types-python-dateutil     2.8.19.14          pyhd8ed1ab_0    conda-forge
typing-extensions         4.8.0                hd8ed1ab_0    conda-forge
typing_extensions         4.8.0              pyha770c72_0    conda-forge
typing_utils              0.1.0              pyhd8ed1ab_0    conda-forge
tzdata                    2023c                h71feb2d_0    conda-forge
unixodbc                  2.3.12               h661eb56_0    conda-forge
uri-template              1.3.0              pyhd8ed1ab_0    conda-forge
urllib3                   2.0.6              pyhd8ed1ab_0    conda-forge
wcwidth                   0.2.8              pyhd8ed1ab_0    conda-forge
webcolors                 1.13               pyhd8ed1ab_0    conda-forge
webencodings              0.5.1              pyhd8ed1ab_2    conda-forge
websocket-client          1.6.4              pyhd8ed1ab_0    conda-forge
wheel                     0.41.2             pyhd8ed1ab_0    conda-forge
xorg-kbproto              1.0.7             h7f98852_1002    conda-forge
xorg-libice               1.1.1                hd590300_0    conda-forge
xorg-libsm                1.2.4                h7391055_0    conda-forge
xorg-libx11               1.8.7                h8ee46fc_0    conda-forge
xorg-libxau               1.0.11               hd590300_0    conda-forge
xorg-libxdmcp             1.1.3                h7f98852_0    conda-forge
xorg-libxext              1.3.4                h0b41bf4_2    conda-forge
xorg-libxrender           0.9.11               hd590300_0    conda-forge
xorg-libxt                1.3.0                hd590300_1    conda-forge
xorg-renderproto          0.11.1            h7f98852_1002    conda-forge
xorg-xextproto            7.3.0             h0b41bf4_1003    conda-forge
xorg-xproto               7.0.31            h7f98852_1007    conda-forge
xz                        5.2.6                h166bdaf_0    conda-forge
yaml                      0.2.5                h7f98852_2    conda-forge
yaml-cpp                  0.8.0                h59595ed_0    conda-forge
zeromq                    4.3.5                h59595ed_0    conda-forge
zipp                      3.17.0             pyhd8ed1ab_0    conda-forge
zlib                      1.2.13               hd590300_5    conda-forge
zstandard                 0.21.0          py311haa97af0_1    conda-forge
zstd                      1.5.5                hfc55251_0    conda-forge
```

## Apt Packages

```

WARNING: apt does not have a stable CLI interface. Use with caution in scripts.

Listing...
adduser/now 3.118ubuntu5 all [installed,local]
apt/now 2.4.10 amd64 [installed,local]
base-files/now 12ubuntu4.4 amd64 [installed,local]
base-passwd/now 3.5.52build1 amd64 [installed,local]
bash/now 5.1-6ubuntu1 amd64 [installed,local]
binutils-common/now 2.38-4ubuntu2.3 amd64 [installed,local]
binutils-x86-64-linux-gnu/now 2.38-4ubuntu2.3 amd64 [installed,local]
binutils/now 2.38-4ubuntu2.3 amd64 [installed,local]
bsdutils/now 1:2.37.2-4ubuntu3 amd64 [installed,local]
bzip2/now 1.0.8-5build1 amd64 [installed,local]
ca-certificates/now 20230311ubuntu0.22.04.1 all [installed,local]
coreutils/now 8.32-4.1ubuntu1 amd64 [installed,local]
cpp-11/now 11.4.0-1ubuntu1~22.04 amd64 [installed,local]
cpp/now 4:11.2.0-1ubuntu1 amd64 [installed,local]
curl/now 7.81.0-1ubuntu1.14 amd64 [installed,local]
dash/now 0.5.11+git20210903+057cd650a4ed-3build1 amd64 [installed,local]
debconf/now 1.5.79ubuntu1 all [installed,local]
debianutils/now 5.5-1ubuntu2 amd64 [installed,local]
diffutils/now 1:3.8-0ubuntu2 amd64 [installed,local]
dpkg/now 1.21.1ubuntu2.2 amd64 [installed,local]
e2fsprogs/now 1.46.5-2ubuntu1.1 amd64 [installed,local]
findutils/now 4.8.0-1ubuntu3 amd64 [installed,local]
fontconfig-config/now 2.13.1-4.2ubuntu5 all [installed,local]
fontconfig/now 2.13.1-4.2ubuntu5 amd64 [installed,local]
fonts-dejavu-core/now 2.37-2build1 all [installed,local]
fonts-dejavu-extra/now 2.37-2build1 all [installed,local]
fonts-dejavu/now 2.37-2build1 all [installed,local]
fonts-liberation/now 1:1.07.4-11 all [installed,local]
fonts-lmodern/now 2.004.5-6.1 all [installed,local]
gcc-11-base/now 11.4.0-1ubuntu1~22.04 amd64 [installed,local]
gcc-11/now 11.4.0-1ubuntu1~22.04 amd64 [installed,local]
gcc-12-base/now 12.3.0-1ubuntu1~22.04 amd64 [installed,local]
gcc/now 4:11.2.0-1ubuntu1 amd64 [installed,local]
gfortran-11/now 11.4.0-1ubuntu1~22.04 amd64 [installed,local]
gfortran/now 4:11.2.0-1ubuntu1 amd64 [installed,local]
git-man/now 1:2.34.1-1ubuntu1.10 all [installed,local]
git/now 1:2.34.1-1ubuntu1.10 amd64 [installed,local]
gpgv/now 2.2.27-3ubuntu2.1 amd64 [installed,local]
grep/now 3.7-1build1 amd64 [installed,local]
gzip/now 1.10-4ubuntu4.1 amd64 [installed,local]
hostname/now 3.23ubuntu2 amd64 [installed,local]
init-system-helpers/now 1.62 all [installed,local]
less/now 590-1ubuntu0.22.04.1 amd64 [installed,local]
libacl1/now 2.3.1-1 amd64 [installed,local]
libapache-pom-java/now 18-1 all [installed,local]
libapt-pkg6.0/now 2.4.10 amd64 [installed,local]
libasan6/now 11.4.0-1ubuntu1~22.04 amd64 [installed,local]
libatomic1/now 12.3.0-1ubuntu1~22.04 amd64 [installed,local]
libattr1/now 1:2.5.1-1build1 amd64 [installed,local]
libaudit-common/now 1:3.0.7-1build1 all [installed,local]
libaudit1/now 1:3.0.7-1build1 amd64 [installed,local]
libbinutils/now 2.38-4ubuntu2.3 amd64 [installed,local]
libblas3/now 3.10.0-2ubuntu1 amd64 [installed,local]
libblkid1/now 2.37.2-4ubuntu3 amd64 [installed,local]
libbrotli1/now 1.0.9-2build6 amd64 [installed,local]
libbsd0/now 0.11.5-1 amd64 [installed,local]
libbz2-1.0/now 1.0.8-5build1 amd64 [installed,local]
libc-bin/now 2.35-0ubuntu3.4 amd64 [installed,local]
libc-dev-bin/now 2.35-0ubuntu3.4 amd64 [installed,local]
libc6-dev/now 2.35-0ubuntu3.4 amd64 [installed,local]
libc6/now 2.35-0ubuntu3.4 amd64 [installed,local]
libcairo2/now 1.16.0-5ubuntu2 amd64 [installed,local]
libcap-ng0/now 0.7.9-2.2build3 amd64 [installed,local]
libcap2/now 1:2.44-1ubuntu0.22.04.1 amd64 [installed,local]
libcbor0.8/now 0.8.0-2ubuntu1 amd64 [installed,local]
libcc1-0/now 12.3.0-1ubuntu1~22.04 amd64 [installed,local]
libcmark-gfm-extensions0.29.0.gfm.3/now 0.29.0.gfm.3-3 amd64 [installed,local]
libcmark-gfm0.29.0.gfm.3/now 0.29.0.gfm.3-3 amd64 [installed,local]
libcom-err2/now 1.46.5-2ubuntu1.1 amd64 [installed,local]
libcommons-logging-java/now 1.2-2 all [installed,local]
libcommons-parent-java/now 43-1 all [installed,local]
libcrypt-dev/now 1:4.4.27-1 amd64 [installed,local]
libcrypt1/now 1:4.4.27-1 amd64 [installed,local]
libctf-nobfd0/now 2.38-4ubuntu2.3 amd64 [installed,local]
libctf0/now 2.38-4ubuntu2.3 amd64 [installed,local]
libcurl3-gnutls/now 7.81.0-1ubuntu1.14 amd64 [installed,local]
libcurl4/now 7.81.0-1ubuntu1.14 amd64 [installed,local]
libdatrie1/now 0.2.13-2 amd64 [installed,local]
libdb5.3/now 5.3.28+dfsg1-0.8ubuntu3 amd64 [installed,local]
libdebconfclient0/now 0.261ubuntu1 amd64 [installed,local]
libdeflate0/now 1.10-2 amd64 [installed,local]
libedit2/now 3.1-20210910-1build1 amd64 [installed,local]
liberror-perl/now 0.17029-1 all [installed,local]
libexpat1/now 2.4.7-1ubuntu0.2 amd64 [installed,local]
libext2fs2/now 1.46.5-2ubuntu1.1 amd64 [installed,local]
libffi8/now 3.4.2-4 amd64 [installed,local]
libfido2-1/now 1.10.0-1 amd64 [installed,local]
libfontbox-java/now 1:1.8.16-2 all [installed,local]
libfontconfig1/now 2.13.1-4.2ubuntu5 amd64 [installed,local]
libfreetype6/now 2.11.1+dfsg-1ubuntu0.2 amd64 [installed,local]
libfribidi0/now 1.0.8-2ubuntu3.1 amd64 [installed,local]
libgcc-11-dev/now 11.4.0-1ubuntu1~22.04 amd64 [installed,local]
libgcc-s1/now 12.3.0-1ubuntu1~22.04 amd64 [installed,local]
libgcrypt20/now 1.9.4-3ubuntu3 amd64 [installed,local]
libgdbm-compat4/now 1.23-1 amd64 [installed,local]
libgdbm6/now 1.23-1 amd64 [installed,local]
libgfortran-11-dev/now 11.4.0-1ubuntu1~22.04 amd64 [installed,local]
libgfortran5/now 12.3.0-1ubuntu1~22.04 amd64 [installed,local]
libglib2.0-0/now 2.72.4-0ubuntu2.2 amd64 [installed,local]
libgmp10/now 2:6.2.1+dfsg-3ubuntu1 amd64 [installed,local]
libgnutls30/now 3.7.3-4ubuntu1.2 amd64 [installed,local]
libgomp1/now 12.3.0-1ubuntu1~22.04 amd64 [installed,local]
libgpg-error0/now 1.43-3 amd64 [installed,local]
libgraphite2-3/now 1.3.14-1build2 amd64 [installed,local]
libgssapi-krb5-2/now 1.19.2-2ubuntu0.2 amd64 [installed,local]
libharfbuzz0b/now 2.7.4-1ubuntu3.1 amd64 [installed,local]
libhogweed6/now 3.7.3-1build2 amd64 [installed,local]
libice6/now 2:1.0.10-1build2 amd64 [installed,local]
libicu70/now 70.1-2 amd64 [installed,local]
libidn2-0/now 2.3.2-2build1 amd64 [installed,local]
libisl23/now 0.24-2build1 amd64 [installed,local]
libitm1/now 12.3.0-1ubuntu1~22.04 amd64 [installed,local]
libjbig0/now 2.1-3.1ubuntu0.22.04.1 amd64 [installed,local]
libjpeg-turbo8/now 2.1.2-0ubuntu1 amd64 [installed,local]
libjpeg8/now 8c-2ubuntu10 amd64 [installed,local]
libk5crypto3/now 1.19.2-2ubuntu0.2 amd64 [installed,local]
libkeyutils1/now 1.6.1-2ubuntu3 amd64 [installed,local]
libkpathsea6/now 2021.20210626.59705-1ubuntu0.1 amd64 [installed,local]
libkrb5-3/now 1.19.2-2ubuntu0.2 amd64 [installed,local]
libkrb5support0/now 1.19.2-2ubuntu0.2 amd64 [installed,local]
liblapack3/now 3.10.0-2ubuntu1 amd64 [installed,local]
libldap-2.5-0/now 2.5.16+dfsg-0ubuntu0.22.04.1 amd64 [installed,local]
liblsan0/now 12.3.0-1ubuntu1~22.04 amd64 [installed,local]
libltdl7/now 2.4.6-15build2 amd64 [installed,local]
liblz4-1/now 1.9.3-2build2 amd64 [installed,local]
liblzma5/now 5.2.5-2ubuntu1 amd64 [installed,local]
libmd0/now 1.0.4-1build1 amd64 [installed,local]
libmount1/now 2.37.2-4ubuntu3 amd64 [installed,local]
libmpc3/now 1.2.1-2build1 amd64 [installed,local]
libmpdec3/now 2.5.1-2build2 amd64 [installed,local]
libmpfr6/now 4.1.0-3build3 amd64 [installed,local]
libncurses6/now 6.3-2ubuntu0.1 amd64 [installed,local]
libncursesw6/now 6.3-2ubuntu0.1 amd64 [installed,local]
libnettle8/now 3.7.3-1build2 amd64 [installed,local]
libnghttp2-14/now 1.43.0-1build3 amd64 [installed,local]
libnsl-dev/now 1.3.0-2build2 amd64 [installed,local]
libnsl2/now 1.3.0-2build2 amd64 [installed,local]
libodbc1/now 2.3.9-5 amd64 [installed,local]
libodbc2/now 2.3.9-5 amd64 [installed,local]
libodbccr2/now 2.3.9-5 amd64 [installed,local]
libodbcinst2/now 2.3.9-5 amd64 [installed,local]
libp11-kit0/now 0.24.0-6build1 amd64 [installed,local]
libpam-modules-bin/now 1.4.0-11ubuntu2.3 amd64 [installed,local]
libpam-modules/now 1.4.0-11ubuntu2.3 amd64 [installed,local]
libpam-runtime/now 1.4.0-11ubuntu2.3 all [installed,local]
libpam0g/now 1.4.0-11ubuntu2.3 amd64 [installed,local]
libpango-1.0-0/now 1.50.6+ds-2ubuntu1 amd64 [installed,local]
libpangocairo-1.0-0/now 1.50.6+ds-2ubuntu1 amd64 [installed,local]
libpangoft2-1.0-0/now 1.50.6+ds-2ubuntu1 amd64 [installed,local]
libpaper-utils/now 1.1.28build2 amd64 [installed,local]
libpaper1/now 1.1.28build2 amd64 [installed,local]
libpcre2-8-0/now 10.39-3ubuntu0.1 amd64 [installed,local]
libpcre3/now 2:8.39-13ubuntu0.22.04.1 amd64 [installed,local]
libpdfbox-java/now 1:1.8.16-2 all [installed,local]
libperl5.34/now 5.34.0-3ubuntu1.2 amd64 [installed,local]
libpixman-1-0/now 0.40.0-1ubuntu0.22.04.1 amd64 [installed,local]
libpng16-16/now 1.6.37-3build5 amd64 [installed,local]
libprocps8/now 2:3.3.17-6ubuntu2 amd64 [installed,local]
libpsl5/now 0.21.0-1.2build2 amd64 [installed,local]
libptexenc1/now 2021.20210626.59705-1ubuntu0.1 amd64 [installed,local]
libpython3-stdlib/now 3.10.6-1~22.04 amd64 [installed,local]
libpython3.10-minimal/now 3.10.12-1~22.04.2 amd64 [installed,local]
libpython3.10-stdlib/now 3.10.12-1~22.04.2 amd64 [installed,local]
libquadmath0/now 12.3.0-1ubuntu1~22.04 amd64 [installed,local]
libreadline8/now 8.1.2-1 amd64 [installed,local]
librtmp1/now 2.4+20151223.gitfa8646d.1-2build4 amd64 [installed,local]
libsasl2-2/now 2.1.27+dfsg2-3ubuntu1.2 amd64 [installed,local]
libsasl2-modules-db/now 2.1.27+dfsg2-3ubuntu1.2 amd64 [installed,local]
libseccomp2/now 2.5.3-2ubuntu2 amd64 [installed,local]
libselinux1/now 3.3-1build2 amd64 [installed,local]
libsemanage-common/now 3.3-1build2 all [installed,local]
libsemanage2/now 3.3-1build2 amd64 [installed,local]
libsepol2/now 3.3-1build1 amd64 [installed,local]
libsm6/now 2:1.2.3-1build2 amd64 [installed,local]
libsmartcols1/now 2.37.2-4ubuntu3 amd64 [installed,local]
libsqlite3-0/now 3.37.2-2ubuntu0.1 amd64 [installed,local]
libss2/now 1.46.5-2ubuntu1.1 amd64 [installed,local]
libssh-4/now 0.9.6-2ubuntu0.22.04.1 amd64 [installed,local]
libssl3/now 3.0.2-0ubuntu1.10 amd64 [installed,local]
libstdc++6/now 12.3.0-1ubuntu1~22.04 amd64 [installed,local]
libsynctex2/now 2021.20210626.59705-1ubuntu0.1 amd64 [installed,local]
libsystemd0/now 249.11-0ubuntu3.10 amd64 [installed,local]
libtasn1-6/now 4.18.0-4build1 amd64 [installed,local]
libtcl8.6/now 8.6.12+dfsg-1build1 amd64 [installed,local]
libteckit0/now 2.5.11+ds1-1 amd64 [installed,local]
libtexlua53/now 2021.20210626.59705-1ubuntu0.1 amd64 [installed,local]
libtexluajit2/now 2021.20210626.59705-1ubuntu0.1 amd64 [installed,local]
libthai-data/now 0.1.29-1build1 all [installed,local]
libthai0/now 0.1.29-1build1 amd64 [installed,local]
libtiff5/now 4.3.0-6ubuntu0.6 amd64 [installed,local]
libtinfo6/now 6.3-2ubuntu0.1 amd64 [installed,local]
libtirpc-common/now 1.3.2-2ubuntu0.1 all [installed,local]
libtirpc-dev/now 1.3.2-2ubuntu0.1 amd64 [installed,local]
libtirpc3/now 1.3.2-2ubuntu0.1 amd64 [installed,local]
libtk8.6/now 8.6.12-1build1 amd64 [installed,local]
libtsan0/now 11.4.0-1ubuntu1~22.04 amd64 [installed,local]
libubsan1/now 12.3.0-1ubuntu1~22.04 amd64 [installed,local]
libudev1/now 249.11-0ubuntu3.10 amd64 [installed,local]
libunistring2/now 1.0-1 amd64 [installed,local]
libuuid1/now 2.37.2-4ubuntu3 amd64 [installed,local]
libwebp7/now 1.2.2-2ubuntu0.22.04.2 amd64 [installed,local]
libx11-6/now 2:1.7.5-1ubuntu0.3 amd64 [installed,local]
libx11-data/now 2:1.7.5-1ubuntu0.3 all [installed,local]
libxau6/now 1:1.0.9-1build5 amd64 [installed,local]
libxaw7/now 2:1.0.14-1 amd64 [installed,local]
libxcb-render0/now 1.14-3ubuntu3 amd64 [installed,local]
libxcb-shm0/now 1.14-3ubuntu3 amd64 [installed,local]
libxcb1/now 1.14-3ubuntu3 amd64 [installed,local]
libxdmcp6/now 1:1.1.3-0ubuntu5 amd64 [installed,local]
libxext6/now 2:1.3.4-1build1 amd64 [installed,local]
libxft2/now 2.3.4-1 amd64 [installed,local]
libxi6/now 2:1.8-1build1 amd64 [installed,local]
libxmu6/now 2:1.1.3-3 amd64 [installed,local]
libxpm4/now 1:3.5.12-1ubuntu0.22.04.2 amd64 [installed,local]
libxrender1/now 1:0.9.10-1build4 amd64 [installed,local]
libxss1/now 1:1.2.3-1build2 amd64 [installed,local]
libxt6/now 1:1.2.1-1 amd64 [installed,local]
libxxhash0/now 0.8.1-1 amd64 [installed,local]
libzstd1/now 1.4.8+dfsg-3build1 amd64 [installed,local]
libzzip-0-13/now 0.13.72+dfsg.1-1.1 amd64 [installed,local]
linux-libc-dev/now 5.15.0-86.96 amd64 [installed,local]
locales/now 2.35-0ubuntu3.4 all [installed,local]
login/now 1:4.8.1-2ubuntu2.1 amd64 [installed,local]
logsave/now 1.46.5-2ubuntu1.1 amd64 [installed,local]
lsb-base/now 11.1.0ubuntu4 all [installed,local]
mawk/now 1.3.4.20200120-3 amd64 [installed,local]
media-types/now 7.0.0 all [installed,local]
mount/now 2.37.2-4ubuntu3 amd64 [installed,local]
nano-tiny/now 6.2-1 amd64 [installed,local]
ncurses-base/now 6.3-2ubuntu0.1 all [installed,local]
ncurses-bin/now 6.3-2ubuntu0.1 amd64 [installed,local]
openssh-client/now 1:8.9p1-3ubuntu0.4 amd64 [installed,local]
openssl/now 3.0.2-0ubuntu1.10 amd64 [installed,local]
pandoc-data/now 2.9.2.1-3ubuntu2 all [installed,local]
pandoc/now 2.9.2.1-3ubuntu2 amd64 [installed,local]
passwd/now 1:4.8.1-2ubuntu2.1 amd64 [installed,local]
perl-base/now 5.34.0-3ubuntu1.2 amd64 [installed,local]
perl-modules-5.34/now 5.34.0-3ubuntu1.2 all [installed,local]
perl/now 5.34.0-3ubuntu1.2 amd64 [installed,local]
preview-latex-style/now 12.2-1ubuntu1 all [installed,local]
procps/now 2:3.3.17-6ubuntu2 amd64 [installed,local]
python3-minimal/now 3.10.6-1~22.04 amd64 [installed,local]
python3.10-minimal/now 3.10.12-1~22.04.2 amd64 [installed,local]
python3.10/now 3.10.12-1~22.04.2 amd64 [installed,local]
python3/now 3.10.6-1~22.04 amd64 [installed,local]
r-base-core/now 4.1.2-1ubuntu2 amd64 [installed,local]
r-cran-rodbc/now 1.3-19-1 amd64 [installed,local]
readline-common/now 8.1.2-1 all [installed,local]
rpcsvc-proto/now 1.4.2-0ubuntu6 amd64 [installed,local]
run-one/now 1.17-0ubuntu1 all [installed,local]
sed/now 4.8-1ubuntu2 amd64 [installed,local]
sensible-utils/now 0.0.17 all [installed,local]
sudo/now 1.9.9-1ubuntu2.4 amd64 [installed,local]
sysvinit-utils/now 3.01-1ubuntu1 amd64 [installed,local]
t1utils/now 1.41-4build2 amd64 [installed,local]
tar/now 1.34+dfsg-1ubuntu0.1.22.04.1 amd64 [installed,local]
teckit/now 2.5.11+ds1-1 amd64 [installed,local]
tex-common/now 6.17 all [installed,local]
texlive-base/now 2021.20220204-1 all [installed,local]
texlive-binaries/now 2021.20210626.59705-1ubuntu0.1 amd64 [installed,local]
texlive-fonts-recommended/now 2021.20220204-1 all [installed,local]
texlive-latex-base/now 2021.20220204-1 all [installed,local]
texlive-latex-extra/now 2021.20220204-1 all [installed,local]
texlive-latex-recommended/now 2021.20220204-1 all [installed,local]
texlive-pictures/now 2021.20220204-1 all [installed,local]
texlive-plain-generic/now 2021.20220204-1 all [installed,local]
texlive-xetex/now 2021.20220204-1 all [installed,local]
tini/now 0.19.0-1 amd64 [installed,local]
tipa/now 2:1.3-21 all [installed,local]
tzdata/now 2023c-0ubuntu0.22.04.2 all [installed,local]
ubuntu-keyring/now 2021.03.26 all [installed,local]
ucf/now 3.0043 all [installed,local]
unixodbc-common/now 2.3.9-5 all [installed,local]
unixodbc-dev/now 2.3.9-5 amd64 [installed,local]
unixodbc/now 2.3.9-5 amd64 [installed,local]
unzip/now 6.0-26ubuntu3.1 amd64 [installed,local]
usrmerge/now 25ubuntu2 all [installed,local]
util-linux/now 2.37.2-4ubuntu3 amd64 [installed,local]
vim-common/now 2:8.2.3995-1ubuntu2.12 all [installed,local]
vim-tiny/now 2:8.2.3995-1ubuntu2.12 amd64 [installed,local]
wget/now 1.21.2-2ubuntu1 amd64 [installed,local]
x11-common/now 1:7.7+23ubuntu2 all [installed,local]
xclip/now 0.13-2 amd64 [installed,local]
xdg-utils/now 1.1.3-4.1ubuntu3~22.04.1 all [installed,local]
xxd/now 2:8.2.3995-1ubuntu2.12 amd64 [installed,local]
zip/now 3.0-12build2 amd64 [installed,local]
zlib1g/now 1:1.2.11.dfsg-2ubuntu9.2 amd64 [installed,local]
```

## R Packages

```
R version 4.3.1 (2023-06-16) -- "Beagle Scouts"
Copyright (C) 2023 The R Foundation for Statistical Computing
Platform: x86_64-conda-linux-gnu (64-bit)

R is free software and comes with ABSOLUTELY NO WARRANTY.
You are welcome to redistribute it under the terms of the
GNU General Public License versions 2 or 3.
For more information about these matters see
https://www.gnu.org/licenses/.
```

```
> installed.packages(.Library)[, c(1,3)]
              Package         Version     
askpass       "askpass"       "1.2.0"     
assertthat    "assertthat"    "0.2.1"     
backports     "backports"     "1.4.1"     
base          "base"          "4.3.1"     
base64enc     "base64enc"     "0.1-3"     
bit           "bit"           "4.0.5"     
bit64         "bit64"         "4.0.5"     
bitops        "bitops"        "1.0-7"     
blob          "blob"          "1.2.4"     
brew          "brew"          "1.0-8"     
brio          "brio"          "1.1.3"     
broom         "broom"         "1.0.5"     
bslib         "bslib"         "0.5.1"     
cachem        "cachem"        "1.0.8"     
callr         "callr"         "3.7.3"     
caret         "caret"         "6.0-94"    
cellranger    "cellranger"    "1.1.0"     
class         "class"         "7.3-22"    
cli           "cli"           "3.6.1"     
clipr         "clipr"         "0.8.0"     
clock         "clock"         "0.7.0"     
codetools     "codetools"     "0.2-19"    
colorspace    "colorspace"    "2.1-0"     
commonmark    "commonmark"    "1.9.0"     
compiler      "compiler"      "4.3.1"     
conflicted    "conflicted"    "1.2.0"     
cpp11         "cpp11"         "0.4.6"     
crayon        "crayon"        "1.5.2"     
credentials   "credentials"   "2.0.1"     
curl          "curl"          "5.1.0"     
data.table    "data.table"    "1.14.8"    
datasets      "datasets"      "4.3.1"     
DBI           "DBI"           "1.1.3"     
dbplyr        "dbplyr"        "2.3.4"     
desc          "desc"          "1.4.2"     
devtools      "devtools"      "2.4.5"     
diagram       "diagram"       "1.6.5"     
dials         "dials"         "1.2.0"     
DiceDesign    "DiceDesign"    "1.9"       
diffobj       "diffobj"       "0.3.5"     
digest        "digest"        "0.6.33"    
downlit       "downlit"       "0.4.3"     
dplyr         "dplyr"         "1.1.3"     
dtplyr        "dtplyr"        "1.3.1"     
e1071         "e1071"         "1.7-13"    
ellipsis      "ellipsis"      "0.3.2"     
evaluate      "evaluate"      "0.22"      
fansi         "fansi"         "1.0.5"     
farver        "farver"        "2.1.1"     
fastmap       "fastmap"       "1.1.1"     
fontawesome   "fontawesome"   "0.5.2"     
forcats       "forcats"       "1.0.0"     
foreach       "foreach"       "1.5.2"     
forecast      "forecast"      "8.21.1"    
fracdiff      "fracdiff"      "1.5-2"     
fs            "fs"            "1.6.3"     
furrr         "furrr"         "0.3.1"     
future        "future"        "1.33.0"    
future.apply  "future.apply"  "1.11.0"    
gargle        "gargle"        "1.5.2"     
generics      "generics"      "0.1.3"     
gert          "gert"          "2.0.0"     
ggplot2       "ggplot2"       "3.4.4"     
gh            "gh"            "1.4.0"     
gitcreds      "gitcreds"      "0.1.2"     
globals       "globals"       "0.16.2"    
glue          "glue"          "1.6.2"     
googledrive   "googledrive"   "2.1.1"     
googlesheets4 "googlesheets4" "1.1.1"     
gower         "gower"         "1.0.1"     
GPfit         "GPfit"         "1.0-8"     
graphics      "graphics"      "4.3.1"     
grDevices     "grDevices"     "4.3.1"     
grid          "grid"          "4.3.1"     
gtable        "gtable"        "0.3.4"     
hardhat       "hardhat"       "1.3.0"     
haven         "haven"         "2.5.3"     
hexbin        "hexbin"        "1.28.3"    
highr         "highr"         "0.10"      
hms           "hms"           "1.1.3"     
htmltools     "htmltools"     "0.5.6.1"   
htmlwidgets   "htmlwidgets"   "1.6.2"     
httpuv        "httpuv"        "1.6.11"    
httr          "httr"          "1.4.7"     
httr2         "httr2"         "0.2.3"     
ids           "ids"           "1.0.1"     
infer         "infer"         "1.0.5"     
ini           "ini"           "0.3.1"     
ipred         "ipred"         "0.9-14"    
IRdisplay     "IRdisplay"     "1.1"       
IRkernel      "IRkernel"      "1.3.2"     
isoband       "isoband"       "0.2.7"     
iterators     "iterators"     "1.0.14"    
jquerylib     "jquerylib"     "0.1.4"     
jsonlite      "jsonlite"      "1.8.7"     
KernSmooth    "KernSmooth"    "2.23-22"   
knitr         "knitr"         "1.44"      
labeling      "labeling"      "0.4.3"     
later         "later"         "1.3.1"     
lattice       "lattice"       "0.21-9"    
lava          "lava"          "1.7.2.1"   
lhs           "lhs"           "1.1.6"     
lifecycle     "lifecycle"     "1.0.3"     
listenv       "listenv"       "0.9.0"     
lmtest        "lmtest"        "0.9-40"    
lubridate     "lubridate"     "1.9.3"     
magrittr      "magrittr"      "2.0.3"     
MASS          "MASS"          "7.3-60"    
Matrix        "Matrix"        "1.6-1.1"   
memoise       "memoise"       "2.0.1"     
methods       "methods"       "4.3.1"     
mgcv          "mgcv"          "1.9-0"     
mime          "mime"          "0.12"      
miniUI        "miniUI"        "0.1.1.1"   
modeldata     "modeldata"     "1.2.0"     
modelenv      "modelenv"      "0.1.1"     
ModelMetrics  "ModelMetrics"  "1.2.2.2"   
modelr        "modelr"        "0.1.11"    
munsell       "munsell"       "0.5.0"     
nlme          "nlme"          "3.1-163"   
nnet          "nnet"          "7.3-19"    
numDeriv      "numDeriv"      "2016.8-1.1"
nycflights13  "nycflights13"  "1.0.2"     
openssl       "openssl"       "2.1.1"     
parallel      "parallel"      "4.3.1"     
parallelly    "parallelly"    "1.36.0"    
parsnip       "parsnip"       "1.1.1"     
patchwork     "patchwork"     "1.1.3"     
pbdZMQ        "pbdZMQ"        "0.3-10"    
pillar        "pillar"        "1.9.0"     
pkgbuild      "pkgbuild"      "1.4.2"     
pkgconfig     "pkgconfig"     "2.0.3"     
pkgdown       "pkgdown"       "2.0.7"     
pkgload       "pkgload"       "1.3.3"     
plogr         "plogr"         "0.2.0"     
plyr          "plyr"          "1.8.9"     
praise        "praise"        "1.0.0"     
prettyunits   "prettyunits"   "1.2.0"     
pROC          "pROC"          "1.18.4"    
processx      "processx"      "3.8.2"     
prodlim       "prodlim"       "2023.08.28"
profvis       "profvis"       "0.3.8"     
progress      "progress"      "1.2.2"     
progressr     "progressr"     "0.14.0"    
promises      "promises"      "1.2.1"     
proxy         "proxy"         "0.4-27"    
ps            "ps"            "1.7.5"     
purrr         "purrr"         "1.0.2"     
quadprog      "quadprog"      "1.5-8"     
quantmod      "quantmod"      "0.4.25"    
R6            "R6"            "2.5.1"     
ragg          "ragg"          "1.2.6"     
randomForest  "randomForest"  "4.7-1.1"   
rappdirs      "rappdirs"      "0.3.3"     
rcmdcheck     "rcmdcheck"     "1.4.0"     
RColorBrewer  "RColorBrewer"  "1.1-3"     
Rcpp          "Rcpp"          "1.0.11"    
RcppArmadillo "RcppArmadillo" "0.12.6.4.0"
RCurl         "RCurl"         "1.98-1.12" 
readr         "readr"         "2.1.4"     
readxl        "readxl"        "1.4.3"     
recipes       "recipes"       "1.0.8"     
rematch       "rematch"       "2.0.0"     
rematch2      "rematch2"      "2.1.2"     
remotes       "remotes"       "2.4.2.1"   
repr          "repr"          "1.1.6"     
reprex        "reprex"        "2.0.2"     
reshape2      "reshape2"      "1.4.4"     
rlang         "rlang"         "1.1.1"     
rmarkdown     "rmarkdown"     "2.25"      
RODBC         "RODBC"         "1.3-21"    
roxygen2      "roxygen2"      "7.2.3"     
rpart         "rpart"         "4.1.21"    
rprojroot     "rprojroot"     "2.0.3"     
rsample       "rsample"       "1.2.0"     
RSQLite       "RSQLite"       "2.3.1"     
rstudioapi    "rstudioapi"    "0.15.0"    
rversions     "rversions"     "2.1.2"     
rvest         "rvest"         "1.0.3"     
sass          "sass"          "0.4.7"     
scales        "scales"        "1.2.1"     
selectr       "selectr"       "0.4-2"     
sessioninfo   "sessioninfo"   "1.2.2"     
shape         "shape"         "1.4.6"     
shiny         "shiny"         "1.7.5.1"   
slider        "slider"        "0.3.1"     
sourcetools   "sourcetools"   "0.1.7-1"   
splines       "splines"       "4.3.1"     
SQUAREM       "SQUAREM"       "2021.1"    
stats         "stats"         "4.3.1"     
stats4        "stats4"        "4.3.1"     
stringi       "stringi"       "1.7.12"    
stringr       "stringr"       "1.5.0"     
survival      "survival"      "3.5-7"     
sys           "sys"           "3.4.2"     
systemfonts   "systemfonts"   "1.0.5"     
tcltk         "tcltk"         "4.3.1"     
testthat      "testthat"      "3.2.0"     
textshaping   "textshaping"   "0.3.7"     
tibble        "tibble"        "3.2.1"     
tidymodels    "tidymodels"    "1.1.1"     
tidyr         "tidyr"         "1.3.0"     
tidyselect    "tidyselect"    "1.2.0"     
tidyverse     "tidyverse"     "2.0.0"     
timechange    "timechange"    "0.2.0"     
timeDate      "timeDate"      "4022.108"  
tinytex       "tinytex"       "0.48"      
tools         "tools"         "4.3.1"     
tseries       "tseries"       "0.10-54"   
TTR           "TTR"           "0.24.3"    
tune          "tune"          "1.1.2"     
tzdb          "tzdb"          "0.4.0"     
urca          "urca"          "1.3-3"     
urlchecker    "urlchecker"    "1.0.1"     
usethis       "usethis"       "2.2.2"     
utf8          "utf8"          "1.2.3"     
utils         "utils"         "4.3.1"     
uuid          "uuid"          "1.1-1"     
vctrs         "vctrs"         "0.6.4"     
viridisLite   "viridisLite"   "0.4.2"     
vroom         "vroom"         "1.6.4"     
waldo         "waldo"         "0.5.1"     
warp          "warp"          "0.2.0"     
whisker       "whisker"       "0.4.1"     
withr         "withr"         "2.5.1"     
workflows     "workflows"     "1.1.3"     
workflowsets  "workflowsets"  "1.0.1"     
xfun          "xfun"          "0.40"      
xml2          "xml2"          "1.3.5"     
xopen         "xopen"         "1.0.0"     
xtable        "xtable"        "1.8-4"     
xts           "xts"           "0.13.1"    
yaml          "yaml"          "2.3.7"     
yardstick     "yardstick"     "1.2.0"     
zip           "zip"           "2.3.0"     
zoo           "zoo"           "1.8-12"    
> 
>
```
