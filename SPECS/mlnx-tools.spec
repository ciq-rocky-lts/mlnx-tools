#
# Copyright (c) 2017 Mellanox Technologies. All rights reserved.
#
# This Software is licensed under one of the following licenses:
#
# 1) under the terms of the "Common Public License 1.0" a copy of which is
#    available from the Open Source Initiative, see
#    http://www.opensource.org/licenses/cpl.php.
#
# 2) under the terms of the "The BSD License" a copy of which is
#    available from the Open Source Initiative, see
#    http://www.opensource.org/licenses/bsd-license.php.
#
# 3) under the terms of the "GNU General Public License (GPL) Version 2" a
#    copy of which is available from the Open Source Initiative, see
#    http://www.opensource.org/licenses/gpl-license.php.
#
# Licensee has the right to choose one of the above licenses.
#
# Redistributions of source code must retain the above copyright
# notice and one of the license notices.
#
# Redistributions in binary form must reproduce both the above copyright
# notice, one of the license notices in the documentation
# and/or other materials provided with the distribution.
#
#

Summary:        Mellanox userland tools and scripts
Name:           mlnx-tools
Version:        2510.0.14
Release:        2%{?dist}
License:        GPLv2 or BSD
Url:            https://github.com/Mellanox/mlnx-tools
Source:         https://github.com/Mellanox/mlnx-tools/releases/download/v%{version}/%{name}-%{version}.tar.gz
BuildArch:      noarch
Obsoletes:      mlnx-ofa_kernel < 5.4, mlnx_en-utils < 5.4
BuildRequires:  make
Requires:       procps-ng

%description
Mellanox userland tools and scripts

%global python_dir %{_datadir}/%{name}/python


%prep
%autosetup


%install
mkdir -p %{buildroot}%{_sbindir}
ln -s usr/sbin %{buildroot}/sbin
touch mlnx-tools-files
export PKG_VERSION="%{version}"
%make_install
sed -i -e '1s/python\>/python3/' %{buildroot}/usr/{s,}bin/* \
        %{buildroot}%{python_dir}/*.py
rm -f %{buildroot}/sbin
mv %{buildroot}/lib %{buildroot}%{_prefix}/lib

install -d %{buildroot}/etc/mellanox/hugepages.d


%files
%license LICENSE
%doc doc/*
%defattr(-,root,root,-)
%{_sbindir}/*
%{_bindir}/*
%{_mandir}/man8/*.8*
%{python_dir}/dcbnetlink.py*
%{python_dir}/netlink.py*
%{_prefix}/lib/udev/mlnx_bf_udev
%{_sysconfdir}/mellanox/hugepages.d


%changelog
* Thu Dec 04 2025 Jonathan Dieter <jdieter@ciq.com> - 2510.0.14-2
- Update for DOCA 3.2.0

* Tue Mar 11 2025 Jonathan Dieter <jdieter@ciq.com> - 25.01-1
- Initial rebuild for Rocky

* Wed May 12 2021 Tzafrir Cohen <nvidia@cohens.org.il> - 5.2.0-1
- MLNX_OFED branch
* Wed Nov  1 2017 Vladimir Sokolovsky <vlad@mellanox.com> - 4.6.0-1
- Initial packaging
