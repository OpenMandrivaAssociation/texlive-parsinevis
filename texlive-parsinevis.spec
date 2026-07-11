%global tl_name parsinevis
%global tl_revision 70776

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.2
Release:	%{tl_revision}.1
Summary:	Scheherazade New adapted for Persian typesetting and scientific writings
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/fonts/parsinevis
License:	ofl
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/parsinevis.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/parsinevis.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This font has been made by editing SIL's "Scheherazade New", making it
more suitable for Persian typesetting. (Scheherazade New has SIL OFL
license.)

