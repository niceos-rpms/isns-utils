Name:           isns-utils
Version:        0.103
Release:        1%{?dist}
Summary:        Utilities for working with iSNS (Internet Storage Name Service)
Summary(ru):    Утилиты для работы с iSNS (Internet Storage Name Service)
License:        LGPL-2.1-or-later
URL:            https://github.com/open-iscsi/open-isns
Source0:        open-isns-%{version}.tar.gz
Source1:        isnsd.service
Patch0:         https://src.fedoraproject.org/rpms/isns-utils/raw/rawhide/f/test_as_installed.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  pkgconfig
BuildRequires:  systemd-devel

Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Requires(post): systemd
Requires(preun): systemd
Requires(postun): systemd

%description
Utilities for iSNS (Internet Storage Name Service) used to register, discover,
and manage iSCSI storage resources on the network.

%description -l ru
Утилиты для iSNS (Internet Storage Name Service), которые позволяют
регистрировать, обнаруживать и управлять iSCSI-ресурсами хранения данных в сети.

%package libs
Summary:        Libraries for iSNS operations
Summary(ru):    Библиотеки для работы с iSNS

%description -n %{name}-libs
Libraries required by iSNS utilities and applications using libisns.

%description -l ru -n %{name}-libs
Библиотеки, необходимые для работы утилит iSNS и приложений, использующих libisns.

%package devel
Summary:        Development files for isns-utils
Summary(ru):    Файлы разработки для isns-utils
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Headers and development files for building applications that use libisns.

%description -l ru -n %{name}-devel
Заголовки и файлы разработки для сборки приложений, использующих libisns.

%prep
%setup -n open-isns-%{version}
%patch -P0 -p1

%build
%meson -Dsecurity=disabled -Dslp=disabled
%meson_build

%install
%meson_install

# RU: Приводим права к норме.
# EN: Normalize file permissions.
chmod 0755 %{buildroot}%{_sbindir}/isns* 2>/dev/null || :
chmod 0755 %{buildroot}%{_libdir}/libisns.so.0 2>/dev/null || :
chmod 0700 %{buildroot}%{_localstatedir}/lib/isns 2>/dev/null || :

# RU: Используем наш unit-файл.
# EN: Use our unit file.
rm -f %{buildroot}%{_unitdir}/isnsd.service
rm -f %{buildroot}%{_unitdir}/isnsd.socket
install -D -m 0644 %{SOURCE1} %{buildroot}%{_unitdir}/isnsd.service

%post
%systemd_post isnsd.service

%preun
%systemd_preun isnsd.service

%postun
%systemd_postun isnsd.service

%ldconfig_scriptlets -n %{name}-libs

%files
%license COPYING
%doc README.md
%{_sbindir}/isnsadm
%{_sbindir}/isnsd
%{_sbindir}/isnsdd
%{_mandir}/man5/*
%{_mandir}/man8/*
%{_unitdir}/isnsd.service
%dir %{_sysconfdir}/isns
%dir %{_localstatedir}/lib/isns
%config(noreplace) %{_sysconfdir}/isns/*

%files libs
%license COPYING
%{_libdir}/libisns.so.0

%files devel
%dir %{_includedir}/libisns
%{_includedir}/libisns/*.h
%{_libdir}/libisns.so
%{_libdir}/pkgconfig/libisns.pc

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 0.103-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
