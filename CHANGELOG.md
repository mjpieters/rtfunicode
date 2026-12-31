# Changelog for rtfunicode

## 2.4 (tbd)

* Correct Unicode range to include all of the Unicode standard (jenam977-dot).
* Encode explicit UTF-16 surrogate pairs without raising UnicodeEncodeError (LinHoMo).

## 2.3 (2026-01-17)

* Drop support for Python 3.9 again.

## 2.2 (2026-01-17)

* Lower the minimum supported python version to 3.9, temporarily, for an
  upstream project.

## 2.1 (2026-01-16)

* Modernized the project development toolchain
  * Bumped minimal supported python version to 3.10
  * Converted the module to a package
  * Added type annotations

## 2.0 (2020-02-03)

* Removed Python 2 compatibility.

## 1.4 (2016-06-13)

* Add a MANIFEST.in template to make sure CHANGES.rst is included in the
  distribution.

## 1.3 (2016-06-06)

* Removed limitations section from README as these were removed in 1.1.

## 1.2 (2016-06-06)

* Correct LICENSE.txt file.

# 1.1 (2016-06-06)

* Support surrogate pairs by using math text-run groups.
* Drop support for Python 3.1 and 3.2; 3.3 - 3.5 are now officially supported.

# 1.0 (2012-06-06)

* Initial release.
