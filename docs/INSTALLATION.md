# Installation

This track runs your solutions with [CSNOBOL4][csnobol4], Phil Budne's portable implementation of SNOBOL4.
It is built from the SIL source of the original Bell Labs SNOBOL4, so your programs behave as SNOBOL4 programs always have.
It runs on Linux, macOS, and other Unix systems, and on Windows under the Windows Subsystem for Linux (WSL).

## Building from source

You need a C compiler, `make`, and `m4`.
Download the source of CSNOBOL4 2.3.3 from [the CSNOBOL4 download area][download], then build and install it:

```shell
tar xzf snobol4-2.3.3.tar.gz
cd snobol4-2.3.3
./configure
make
sudo make install
```

`make install` puts the `snobol4` command and its library of include files on your system.
The tests of this track include one of those files, `bq.sno`.

## Checking the installation

Save this two-line program as `hello.sno`:

```snobol4
        OUTPUT  =  'Hello, World!'
END
```

Then run it:

```shell
snobol4 -b hello.sno
```

It should print `Hello, World!`.
The `-b` option leaves out the startup banner.

[csnobol4]: https://www.regressive.org/snobol4/csnobol4/
[download]: https://ftp.regressive.org/snobol4/
