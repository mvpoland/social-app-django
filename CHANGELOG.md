# Change Log

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](http://keepachangelog.com/)
and this project adheres to [Semantic Versioning](http://semver.org/).

## 3.2.1 - 2026-12-04

### Added
- Support for Django 4.2 and Python 3.10 and 3.11

### Changed
- `social-auth-core` is pinned to 3.3.3.3, the release of our fork that supports Django 4.2. 3.2.0
  required `social-auth-core>=3.3.3`, which pip resolves to upstream's releases on PyPI (4.7.0 on
  Python 3.9) instead of our fork
- Django is required to be older than 5.0 (`Django>=3.2,<5.0`); the classifiers list Python 3.9 to
  3.11 and Django 3.2 and 4.2
- With `SOCIAL_AUTH_POSTGRES_JSONFIELD`, `JSONField` is based on `django.db.models.JSONField`
  instead of `django.contrib.postgres.fields.JSONField`, which Django 4.0 removed. Values are
  stored and read as before, on Django 3.2 and 4.2
- The app config sets `default_auto_field` to `AutoField`, the type the migrations create, so a
  project whose `DEFAULT_AUTO_FIELD` is `BigAutoField` gets no migrations for `social_django`, and
  a project without the setting no `models.W042` warnings
- The tests run with tox on Python 3.9 to 3.11 and Django 3.2 and 4.2, also on CircleCI

## 3.2.0 - 2026-05-28

### Changed
- Python 3.9 and Django 3.2 or newer are required. The dependency `social-auth-core==3.3.3.2`
  became `social-auth-core>=3.3.3`, and `six` is no longer a dependency
- Removed the code for Python 2 and for Django before 3.2: the `social_django.compat` module, the
  use of `six` and `default_app_config`. The app config moved from `social_django.config` to
  `social_django.apps`, where Django 3.2 finds it without `default_app_config`
- Replaced Django APIs that Django 3.0 and 3.1 deprecated: `url()` with `re_path()`, `urlquote()`
  with `urllib.parse.quote()`, `force_text()` with `force_str()`
- The `BaseAuth.__init__` monkey patch is skipped when `social_core` cannot be imported, so that
  `setup.py` can import the package to read its version
- `setup.py` has no classifiers and no long description any more
- CircleCI runs the tests on Python 3.9 and installs packages from AWS CodeArtifact

## 3.1.1 to 3.1.4

Releases of this fork, published only to our package index (upstream went from 3.1.0 to 3.3.0).
They are not described here.

## [3.1.0](https://github.com/python-social-auth/social-app-django/releases/tag/3.1.0) - 2018-10-31

### Changed
- Updated `JSONField.from_db_value` signature to support multiple Django
  versions by accepting just the needed parameters.

## [3.0.0](https://github.com/python-social-auth/social-app-django/releases/tag/3.0.0) - 2018-10-28

### Changed
- Reduce log level of exceptions to `INFO` if messages app is installed
- Encode association secret with `encodebytes` if available
- Decode association secret for proper storage
- Remove obsolete code from JSONField
- Pass `user` as keyword argument to `do_complete`
- Cleanup `username` when using email as username
- Drop Python 3.3 support
- Correct spelling errors
- Correct version that renamed `field.rel`
- Reduce error logs in `SocialAuthExceptionMiddleware`

## [2.1.0](https://github.com/python-social-auth/social-app-django/releases/tag/2.1.0) - 2017-12-22

### Changed
- Use Django `urlquote` since it handles unicode
- Remove version check in favor of import error catch
- Remove call to deprecated method `_get_val_from_obj()`
- Drop Python 3.3 support

## [2.0.0](https://github.com/python-social-auth/social-app-django/releases/tag/2.0.0) - 2017-10-28

### Changed
- Better default when checking if the middleware should raise the exception
- Update `JSONField` default value to `dict` callable
- Updated `authenticate()` parameters cleanup to avoid double arguments errors
- Fix imports to bring Django 2.0 support
- Admin friendly label
- Old Django versions (1.8 and below) compatibility dropped
- Python 3.6 and Django 2.0 tests
- Management command to clean stale data (partial sessions and codes)

### Added
- Added `JSONField` support PostgreSQL builtin option if configured
- Added strategy / models / views tests
- Added timestamps to Partial and Code models

## [1.2.0](https://github.com/python-social-auth/social-app-django/releases/tag/1.2.0) - 2017-05-06

### Added
- Check for a `MAX_SESSION_LENGTH` setting when logging in and setting session expiry.

### Changed
- Addded `on_cascade` clauses to migrations.
- Restrict association URL to just integer ids

## [1.1.0](https://github.com/python-social-auth/social-app-django/releases/tag/1.1.0) - 2017-02-10

### Added
- Authenticate cleanup method override to discard request parameter
  getting passed starting from Django 1.11

## [1.0.1](https://github.com/python-social-auth/social-app-django/releases/tag/1.0.1) - 2017-01-29

### Changed
- Remove migration replacement to nonexistent reference
- Ensure atomic transaction if active

## [1.0.0](https://github.com/python-social-auth/social-app-django/releases/tag/1.0.0) - 2017-01-22

### Added
- Partial pipeline DB storage implementation
- Explicit app_label definition in model classes

### Changed
- Monkey patch BaseAuth to load the current strategy to workaround django load_backend() call
- Remove usage of set/get current strategy methods
- Remove usage of `social_auth` related name since it should be consider a simple helper.

## [0.1.0](https://github.com/python-social-auth/social-app-django/releases/tag/0.1.0) - 2016-12-28

### Added
- Let Django resolve URL when getting from settings (port of [#905](https://github.com/omab/python-social-auth/pull/905)
  by webjunkie)
- Add setting to fine-tune admin search fields (port of [#1035](https://github.com/omab/python-social-auth/pull/1035)
  by atugushev)

### Changed
- Fixed `REDIRECT_URL_VALUE` value to be quoted by default.
  Refs [#875](https://github.com/omab/python-social-auth/issues/875)
- Django strategy should respect X-Forwarded-Port (port of [#841](https://github.com/omab/python-social-auth/pull/841)
  by omarkhan)
- Fixed use of old private API (port of [#822](https://github.com/omab/python-social-auth/pull/822)
  by eranmarom)
- Add ON DELETE CASCADE for user fk (port of [#1015](https://github.com/omab/python-social-auth/pull/1015)
  by artofhuman)
- Avoid usage of SubfieldBase on 1.8 and 1.9 versions (port of [#1008](https://github.com/omab/python-social-auth/pull/1008)
  by tom-dalton-fanduel)

## [0.0.1](https://github.com/python-social-auth/social-app-django/releases/tag/0.0.1) - 2016-11-27

### Changed
- Split from the monolitic [python-social-auth](https://github.com/omab/python-social-auth)
  codebase
