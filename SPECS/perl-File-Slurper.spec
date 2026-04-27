Name:           perl-File-Slurper
Version:        0.014
Release:        1%{?dist}
Summary:        Read and write files in one operation
Summary(ru):    Чтение и запись файлов в одну операцию
License:        Artistic-1.0-Perl
URL:            https://metacpan.org/pod/File::Slurper
Source0:        https://www.cpan.org/authors/id/L/LE/LEONT/File-Slurper-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)
# RU: Зависимость для тестирования.
# EN: Dependency for tests.
BuildRequires:  perl(Test::Warnings) >= 0.033

Requires:       perl

%description
File::Slurper provides simple, fast, and safe functions for reading and writing
files in one operation, with correct UTF-8 and newline handling when requested.

%description -l ru
File::Slurper — Perl-модуль для быстрого и безопасного чтения и записи файлов
«в один вызов», с удобной обработкой кодировок и переводов строк при необходимости.

%prep
%setup -q -n File-Slurper-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%check
%{__make} test

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} %{buildroot}

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 0.014-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
