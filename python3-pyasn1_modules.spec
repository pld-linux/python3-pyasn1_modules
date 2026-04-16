#
# Conditional build:
%bcond_without	tests	# unit tests

Summary:	ASN.1 modules for Python
Summary(pl.UTF-8):	Moduły ASN.1 dla Pythona
Name:		python3-pyasn1_modules
Version:	0.4.2
Release:	1
License:	BSD
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/pyasn1-modules/
Source0:	https://files.pythonhosted.org/packages/source/p/pyasn1-modules/pyasn1_modules-%{version}.tar.gz
# Source0-md5:	799696cd892940f63904dcd9b0fa96bf
URL:		https://github.com/etingof/pyasn1-modules
BuildRequires:	python3 >= 1:3.8
BuildRequires:	python3-setuptools
%if %{with tests}
BuildRequires:	python3-pyasn1 >= 0.6.1
BuildRequires:	python3-pyasn1 < 0.7
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
Requires:	python3-modules >= 1:3.8
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This is a small but growing collection of ASN.1 data structures
expressed in Python terms using pyasn1 data model.

It's thought to be useful to protocol developers and testers.

%description -l pl.UTF-8
Ten pakiet to mała, ale wciąż rosnąca kolekcja struktur danych ASN.1
wyrażona w Pythonie przy użyciu modelu danych pyasn1.

Jest rozwijana z myślą o programistach i testerach protokołów.

%prep
%setup -q -n pyasn1_modules-%{version}

%build
%py3_build

%if %{with tests}
%{__python3} -m tests
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install

install -d $RPM_BUILD_ROOT%{_examplesdir}/python3-pyasn1_modules-%{version}
cp -p tools/*.py $RPM_BUILD_ROOT%{_examplesdir}/python3-pyasn1_modules-%{version}
%{__sed} -i -e '1s,/usr/bin/env python,%{__python3},' $RPM_BUILD_ROOT%{_examplesdir}/python3-pyasn1_modules-%{version}/*.py

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGES.txt LICENSE.txt README.md
%{py3_sitescriptdir}/pyasn1_modules
%{py3_sitescriptdir}/pyasn1_modules-%{version}-py*.egg-info
%{_examplesdir}/python3-pyasn1_modules-%{version}
