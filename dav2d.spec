%define major 1
%define libname %mklibname dav2d
%define devname %mklibname dav2d -d

#define _disable_lto 1
#define snapshot 20260502

Name:		dav2d
Version:	0.0.1
Release:	1
Summary:	AV2 cross-platform decoder
License:	BSD-2-Clause
Group:		System/Libraries
URL:		https://code.videolan.org/videolan/dav2d
%if 0%{?snapshot:1}
Source0:	https://code.videolan.org/videolan/dav2d/-/archive/master/dav2d-master.tar.bz2#/dav2d-%{snapshot}.tar.gz
%else
Source0:	https://code.videolan.org/videolan/dav2d/-/archive/%{version}/%{name}-%{version}.tar.gz
%endif
# created locally post-install with: help2man --no-info -o dav2d.1 --no-discard-stderr dav2d
Source10:	dav2d.1
Source100:	%{name}.rpmlintrc

Patch0:	dav2d-0.0.1-fix-doc-building.patch

BuildSystem:	meson
BuildOption:	-Denable_asm=true
BuildOption:	-Denable_docs=true

BuildRequires:	doxygen
BuildRequires:	fdupes
BuildRequires:	graphviz
BuildRequires:	help2man
%ifarch %{ix86} %{x86_64}
BuildRequires:	nasm
%endif
BuildRequires:	meson
BuildRequires:	ninja
BuildRequires:	pkgconfig(libxxhash)

Requires:	%{libname} = %{EVRD}
Suggests:	%{name}-doc = %{EVRD}

%description
dav2d is a new AV2 cross-platform Decoder, open-source, and focused on
speed and correctness.

dav2d is currently in 'pre-release' status as the AV2 spec is
currently non-final.

%package -n %{libname}
Summary:	Library files for dav2d
Group:		System/Libraries

%description -n %{libname}
Library files for dav2d, the AV2 cross-platform Decoder.

dav2d is currently in 'pre-release' status as the AV2 spec is
currently non-final.

%package -n %{devname}
Summary:	Development files for %{name}
Group:		Development/C
Requires:	%{libname} = %{EVRD}
Suggests:	%{name}-doc = %{EVRD}

%description -n %{devname}
Development files (Headers etc.) for %{name}, the AV2 cross-platform Decoder.

dav2d is currently in 'pre-release' status as the AV2 spec is
currently non-final.

%package -n %{name}-doc
Summary:	Documentation for %{name}
Group:	Documentation
BuildArch:	noarch

%description -n %{name}-doc
Documentation for %{name}, the AV2 cross-platform Decoder.

%prep -a
# fix version number, otherwise dav2d cli tool reports an incorrect
# --version vs package version
# NOTE check the meson.build file next release to see if this is fixed
sed -i "s/version: '0.1.0'/version: '%{version}'/" meson.build

%build -a
# build html docs
%__ninja -C build doc/html

%install -a
# install built docs
install -dpm 0755 %{buildroot}%{_docdir}/%{name}-doc/html
mv build/doc/htmldir/html %{buildroot}%{_docdir}/%{name}-doc
# install man page
install -dpm 0755 %{buildroot}%{_mandir}/man1
cp -p %{S:10} %{buildroot}%{_mandir}/man1

# run fdupes on html docs
%fdupes %{buildroot}%{_docdir}/%{name}-doc/html

%check
%meson_test

%files
%license COPYING doc/PATENTS
%doc CONTRIBUTING.md NEWS README.md THANKS.md
%{_bindir}/%{name}
%{_mandir}/man1/%{name}.1*

%files -n %{libname}
%{_libdir}/libdav2d.so.%{major}*

%files -n %{devname}
%{_includedir}/dav2d/*.h
%{_libdir}/libdav2d.so
%{_libdir}/pkgconfig/%{name}.pc

%files -n %{name}-doc
%{_docdir}/%{name}-doc/html
