Name:           scdoc
Version:        1.11.3
Release:        1%{?dist}
Summary:        Tool for generating roff manual pages
Summary(ru):    Утилита для генерации roff man-страниц
License:        MIT
URL:            https://git.sr.ht/~sircmpwn/%{name}
Source0:        %{url}/archive/%{version}.tar.gz#/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  sed

%description
scdoc is a tool designed to make the process of writing man pages more
friendly. It reads scdoc syntax from stdin and writes roff to stdout, suitable
for reading with man.

%description -l ru
scdoc — утилита, упрощающая написание man-страниц. Она читает разметку scdoc из
stdin и выводит roff в stdout, пригодный для просмотра через man.

%prep
%autosetup -p1

# RU: Отключаем статическую линковку.
# EN: Disable static linking.
sed -i '/-static/d' Makefile

# RU: Используем INSTALL, предоставляемый RPM (учитывает DESTDIR/права/владельца).
# EN: Use INSTALL provided by RPM (respects DESTDIR/permissions/ownership).
sed -i 's/^[[:space:]]*install[[:space:]]/	$(INSTALL) /g' Makefile

%build
%make_build PREFIX=%{_prefix}

%install
%make_install PREFIX=%{_prefix}

%check
make check %{?_smp_mflags}

%files
%license COPYING
%doc README.md
%{_bindir}/%{name}
%{_mandir}/man1/%{name}.1*
%{_mandir}/man5/%{name}.5*
%{_datadir}/pkgconfig/%{name}.pc

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 1.11.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
