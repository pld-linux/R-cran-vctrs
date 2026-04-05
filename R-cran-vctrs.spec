%define		fversion	%(echo %{version} |tr r -)
%define		modulename	vctrs
Summary:	Vector helpers
Name:		R-cran-%{modulename}
Version:	0.7.2
Release:	1
License:	MIT
Group:		Applications/Math
Source0:	https://cran.r-project.org/src/contrib/%{modulename}_%{fversion}.tar.gz
# Source0-md5:	64c78fe32dad5f8692f8c775b22d402d
URL:		https://cran.r-project.org/package=%{modulename}
BuildRequires:	R
BuildRequires:	R-cran-cli
BuildRequires:	R-cran-glue
BuildRequires:	R-cran-lifecycle
BuildRequires:	R-cran-rlang >= 1.1.0
Requires:	R
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Vector helpers.

%prep
%setup -q -c

%build
R CMD build --no-build-vignettes %{modulename}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_libdir}/R/library
R CMD INSTALL %{modulename} --library=$RPM_BUILD_ROOT%{_libdir}/R/library

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc %{modulename}/DESCRIPTION
%{_libdir}/R/library/%{modulename}
