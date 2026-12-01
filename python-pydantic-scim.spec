Name:		python-pydantic-scim
Version:	0.0.8
Release:	1
Summary:	Pydantic types for SCIM
License:	MIT
Group:		Development/Python
URL:		https://chalk.ai
Source0:	pydantic-scim-0.0.8.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)


%description
Pydantic types for SCIM.

%prep
%setup -q -n pydantic-scim-0.0.8
# The version is read from _version.py. setup_requires still asks pip for
# setuptools_scm, and the ABF build has no network.
sed -i '/setup_requires=\[/,/],/d' setup.py

%files
%license LICENSE
%doc README.md
%{python_sitelib}/pydantic_scim-%{version}-py%{pyver}.egg-info
%{python_sitelib}/pydanticscim
