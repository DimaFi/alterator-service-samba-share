%define _unpackaged_files_terminate_build 1
%define service service-samba-shares
Name: alterator-service-samba-shares
Version: 0.4
Release: alt1

Summary: Service for managment samba shares
License: GPLv3
Group: System/Configuration/Other
URL: https://gitlab.basealt.space/alt/alterator-service-samba-shares

BuildArch: noarch
Source: %name-%version.tar

BuildRequires(pre): rpm-macros-alterator

Requires: alterator-module-executor
Requires: alterator-interface-service
Requires: alterator-entry

%description
Service for management samba shares.

%prep
%setup

%install
mkdir -p %buildroot%_alterator_datadir/services
mkdir -p %buildroot%_localstatedir/alterator/service/%service/config-backup
mkdir -p %buildroot%_localstatedir/alterator/service/%service/backup

install -p -D -m755 src/%service %buildroot%_bindir/%service
install -p -D -m644 src/%service.backend %buildroot%_alterator_datadir/backends/%service.backend
install -p -D -m644 src/%service.service %buildroot%_alterator_datadir/services/%service.service

%files
%_alterator_datadir/backends/%service.backend
%_alterator_datadir/services/%service.service
%_bindir/%service

%changelog
* Thu Jan 29 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.4-alt1
- Change resources (thx Dmitry Filippenko)
- Add optional overwrite protection for backups (thx Dmitry Filippenko)
- Improve CLI handling and Samba installation checks (thx Dmitry Filippenko)
- Fix actl status output (thx Dmitry Filippenko)
- Fix processing of nested enum parameters when selecting an
  operation (thx Dmitry Filippenko)
- Fix start/stop button (thx Dmitry Filippenko)
- Add 'exit_status = true' for new version of executor (thx Dmitry Filippenko)
- ci: add secret scanning (thx Maria Alexeeva)

* Wed Nov 26 2025 Evgenii Sozonov <arzdez@altlinux.org> 0.3-alt1
- Add acl managment
- Add backup and restore for shated folders
- Any fixes

* Tue Sep 16 2025 Evgenii Sozonov <arzdez@altlinux.org> 0.2-alt1
- Fix delete (thx Dmitry Filippenko)
- Add backup and restore shared folders (thx Dmitry Filippenko)
- Fix located backups (thx Dmitry Filippenko)

* Tue Jul 26 2025 Dmitry Filippenko <dmitfilippenko@yandex.ru> 0.1-alt1
- Initial commit
