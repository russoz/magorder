# CHANGELOG


## v0.22.0 (2027-01-02)

### Build System

- Add pre-commit hooks ([#4](https://github.com/russoz/magorder/pull/4),
  [`b3f9bc8`](https://github.com/russoz/magorder/commit/b3f9bc8ac78725c37ed69cbe2778ec1d9a2aaba6))

- Add support for Python 3.15
  ([`54c9f07`](https://github.com/russoz/magorder/commit/54c9f0727a56abd311bebdd5a4a7f05aedf6a03a))

### Code Style

- Fix ruff findings ([#4](https://github.com/russoz/magorder/pull/4),
  [`b3f9bc8`](https://github.com/russoz/magorder/commit/b3f9bc8ac78725c37ed69cbe2778ec1d9a2aaba6))

### Continuous Integration

- **release**: Use a token for Codecov uploads
  ([`862b3a5`](https://github.com/russoz/magorder/commit/862b3a5e32cef772e260b187c7dd480c9d4bcca9))

### Documentation

- Remove types from docstrings ([#4](https://github.com/russoz/magorder/pull/4),
  [`b3f9bc8`](https://github.com/russoz/magorder/commit/b3f9bc8ac78725c37ed69cbe2778ec1d9a2aaba6))

### Features

- Provide units through a class, with text lookup, magnitude limits and prefix sets
  ([#4](https://github.com/russoz/magorder/pull/4),
  [`b3f9bc8`](https://github.com/russoz/magorder/commit/b3f9bc8ac78725c37ed69cbe2778ec1d9a2aaba6))

- Replace magnitude orders with units and quantities
  ([`3bfa3c5`](https://github.com/russoz/magorder/commit/3bfa3c534b7471adfa20274a51d04cf1061305f5))


## v0.21.0 (2027-01-01)

### Build System

- Migrate packaging from setuptools to Poetry
  ([`81924b8`](https://github.com/russoz/magorder/commit/81924b8787ad9dfe6e5fa4eed85c2225bc46f0bf))

- Require Python 3.11 or newer
  ([`7b3542b`](https://github.com/russoz/magorder/commit/7b3542bb630b5f9d92b46a328f3c73e53d278eee))

### Chores

- **gitignore**: Ignore coverage.xml
  ([`683013a`](https://github.com/russoz/magorder/commit/683013a65fa9f44ab4d0cdc59db7fbaab07c4e39))

### Continuous Integration

- Use a separate concurrency group for each branch
  ([`b57bcd3`](https://github.com/russoz/magorder/commit/b57bcd34b2186c13599d8de9b762ac7e790ea7a3))

- **dependabot**: Add configuration for pip and GitHub Actions
  ([`e370291`](https://github.com/russoz/magorder/commit/e3702910644b37da969f008e622d148ab368f477))

- **deps**: Bump the ci group with 3 updates
  ([`ae156da`](https://github.com/russoz/magorder/commit/ae156dad48533f3128f0b13b2475c0fbfde35290))

- **pylint**: Disable too-many-positional-arguments
  ([`edcf6da`](https://github.com/russoz/magorder/commit/edcf6da0266ab4a842dca0a0113eb8f55ef22ab9))

- **release**: Publish to PyPI with Trusted Publishing
  ([`af82729`](https://github.com/russoz/magorder/commit/af82729ddf99020c033f4bab47dd49b30149316b))

### Documentation

- **changelog**: Add changelog
  ([`ba39b00`](https://github.com/russoz/magorder/commit/ba39b00817511690bfa1c040aa77bea9383953b4))

### Features

- **release**: Derive version and changelog from commit messages
  ([`6c4c64b`](https://github.com/russoz/magorder/commit/6c4c64b88a544e7bc64189657189fd0cc33d5b13))

### Testing

- **coverage**: Add config for coverage
  ([`0255836`](https://github.com/russoz/magorder/commit/0255836f6776741fe13093963c5dc6e7faa2fc17))


## v0.20.0 (2022-10-10)

### Bug Fixes

- Fix bug when magnitude_specs is unsorted
  ([`93fae40`](https://github.com/russoz/magorder/commit/93fae40c99a4fd4eecc3709eee5910e3085a396c))

### Continuous Integration

- Remove coverage from build workflow
  ([`d573f4c`](https://github.com/russoz/magorder/commit/d573f4c6bf73e234113fa27a66f069ddaa98d331))

### Documentation

- Adjust few comments
  ([`dd98991`](https://github.com/russoz/magorder/commit/dd98991385d929f893b4280e41abe504935770f9))

### Refactoring

- Add docs + minor refactor
  ([`24618e9`](https://github.com/russoz/magorder/commit/24618e98edd56fae8901846fb52332376821518f))

- Refactor parameter decimals to constructor
  ([`57d9983`](https://github.com/russoz/magorder/commit/57d998379a90a894230be07d02de6b9ad0196bb7))

- Renamed BaseMagnitudeUnit to MagnitudeUnit
  ([`18bd0e5`](https://github.com/russoz/magorder/commit/18bd0e5d0630f104475d62238fec8f6c5aee54f5))


## v0.19.0 (2022-10-09)

### Code Style

- Add editor modelines
  ([`a76f85d`](https://github.com/russoz/magorder/commit/a76f85d4c3d5c03774c883f192191d6751d623dd))

### Continuous Integration

- **release**: Tidy up the release workflow
  ([`7dda4f5`](https://github.com/russoz/magorder/commit/7dda4f5f8387c25fe23c7f3c4fc83a1f57fdf163))

### Refactoring

- Add documentation to most of base.py + tests
  ([`f7bb165`](https://github.com/russoz/magorder/commit/f7bb1652744ec68d33053f2a392fde55f19cabb9))

- Refactored MagnitudeOrder.symbols() to .prefix()
  ([`96740fa`](https://github.com/russoz/magorder/commit/96740faa1380779a7bbf1f7e18946721462d5c45))

- Rename BaseMagnitudeOrder to MagnitudeSystem
  ([`e937e7d`](https://github.com/russoz/magorder/commit/e937e7d323e5759f00e83be8cc08b165014eb23b))

- Renamed param in MagnitudeSystem constructor
  ([`ee9a7a9`](https://github.com/russoz/magorder/commit/ee9a7a9c52ee72ec2dc718b9a011b4651b9d819b))


## v0.18.0 (2022-10-09)

### Testing

- Add tests for invalid units
  ([`ce03903`](https://github.com/russoz/magorder/commit/ce039033a00f2dc14bf55f6a8ca3e303345f752c))


## v0.17.0 (2022-10-09)

### Chores

- **gitignore**: Add .coverage to .gitignore
  ([`4c85f20`](https://github.com/russoz/magorder/commit/4c85f20542d26ac1811890ccea5ebf835bbc721e))

### Testing

- Add tests for BaseMagnitudeOrder
  ([`d85009c`](https://github.com/russoz/magorder/commit/d85009c38d25ea8e66d34fe596a6f424f6b36f6c))

- Add tests for BaseMagnitudeOrder
  ([`8e23045`](https://github.com/russoz/magorder/commit/8e2304527bdcb9887b92194b603476e1c9a509ce))

- Add tests for BaseMagnitudeUnit
  ([`0f79a35`](https://github.com/russoz/magorder/commit/0f79a3553cb28bada29d951f489ffbbd0d642bec))


## v0.16.0 (2022-10-09)

### Continuous Integration

- Move codecov publishing to release workflow
  ([`62105cb`](https://github.com/russoz/magorder/commit/62105cb9463b1ac9a2c236e2c3dfc5508f90012f))

### Documentation

- **readme**: Adjust README to latest changes
  ([`6b1e85c`](https://github.com/russoz/magorder/commit/6b1e85c3573ad43ea972e7bf072522472f06e507))

- **readme**: Fix typo in README
  ([`9577b9b`](https://github.com/russoz/magorder/commit/9577b9bf42f9d89a30886880b35b8e99b835e689))

### Features

- **stdsi**: Add tests and alias K to k prefix in StdSI
  ([`28be1c7`](https://github.com/russoz/magorder/commit/28be1c7294744239602e52717858991f2b3dcff7))


## v0.15.0 (2022-10-09)

### Features

- Big revamp (breaking changes)
  ([`4737b51`](https://github.com/russoz/magorder/commit/4737b510c738fab064e29b15ab0b9e734efd61c0))


## v0.14.0 (2022-10-09)

### Continuous Integration

- **release**: Fix names release workflow
  ([`00e2080`](https://github.com/russoz/magorder/commit/00e20804ea167c616045bdb47f2c2f186ec04b64))

### Documentation

- **readme**: Add codecov badge to README
  ([`0bc3cd6`](https://github.com/russoz/magorder/commit/0bc3cd637a171d1820bf1fa00d19b04c8ae2d7f4))

- **readme**: Improve the README file
  ([`08205e2`](https://github.com/russoz/magorder/commit/08205e2a1b4ff4f51b2c57f38810c0af043ef2c9))

### Testing

- **stdsi**: Add tests to showcase using `decimals`
  ([`b1c6fc8`](https://github.com/russoz/magorder/commit/b1c6fc893bc9ceec63d7bc3648de398cb886e6b0))

- **tox**: Add py310 to tox.ini
  ([`5d2ce93`](https://github.com/russoz/magorder/commit/5d2ce931057df7649b53e8202f1deeb17a61d32b))


## v0.13.0 (2022-10-08)

### Continuous Integration

- **release**: Remove tentative ref for workflow_dispatch
  ([`72d1038`](https://github.com/russoz/magorder/commit/72d103892d15c1358275d50cefddfd135113dd59))

- **release**: Tidy up release workflow
  ([`d06006d`](https://github.com/russoz/magorder/commit/d06006dae0efe182a63e9867996b2ff55aeecc7e))


## v0.12.0 (2022-10-08)

### Continuous Integration

- **release**: Add tentative ref for workflow_dispatch
  ([`3e8b254`](https://github.com/russoz/magorder/commit/3e8b2540d5279c29f20e5ca0ea71127caf84abb5))


## v0.11.0 (2022-10-08)

### Continuous Integration

- **release**: Add explicit push --tags to release workflow
  ([`d140057`](https://github.com/russoz/magorder/commit/d1400579edcfe5c46de9bd03bf62ee5005d3980c))


## v0.10.0 (2022-10-08)


## v0.9.0 (2022-10-08)


## v0.8.0 (2022-10-08)

### Continuous Integration

- Add concurrency control in python-package workflow
  ([`b8d0883`](https://github.com/russoz/magorder/commit/b8d0883c86ab17bd414d873688d403cbc202030a))

- **release**: Add write permission for release workflow
  ([`6654d4b`](https://github.com/russoz/magorder/commit/6654d4bc64ba88d01569d6c7f663c9f55831f421))


## v0.7.0 (2022-10-08)

### Build System

- **bumpversion**: Add tag by default in bumpversion
  ([`305cc6b`](https://github.com/russoz/magorder/commit/305cc6bff77ef69417735543cf4ccdf8297303be))


## v0.6.0 (2022-10-08)

### Continuous Integration

- Add coverage report
  ([`bd9d97f`](https://github.com/russoz/magorder/commit/bd9d97f714aeb88fbf654283b2b1d341268934c0))

- Test GH workflows
  ([`996bc33`](https://github.com/russoz/magorder/commit/996bc332e0430014c58354bccf48c957c3746add))

- Try adding coverage report
  ([`f69e087`](https://github.com/russoz/magorder/commit/f69e08797f2fbcbd033f619dd7a0c051ad62f2f4))

- Try adding coverage report, job dependency
  ([`6bc5661`](https://github.com/russoz/magorder/commit/6bc5661e837839819920d18794b96797dfe71535))

- Try adding coverage report, test 3
  ([`ecfc52c`](https://github.com/russoz/magorder/commit/ecfc52ce48eb22eef1a605edd99035f1672d7505))

- **codecov**: Add codecov.yml file
  ([`db64e64`](https://github.com/russoz/magorder/commit/db64e64c58632a9b3cc8facf84737fe259c24ad4))

- **release**: Add concurrency control in release workflow
  ([`b5ff774`](https://github.com/russoz/magorder/commit/b5ff7748b76c808fc0fffbb25efbbfc6d8d7e3d1))

- **release**: Add git config
  ([`087e212`](https://github.com/russoz/magorder/commit/087e212e62b771132aee03e6fd51fbc98b33ddc8))

- **release**: Add git-push step to release
  ([`2d1b42d`](https://github.com/russoz/magorder/commit/2d1b42d94f337d8ddd65f9d868b1f4f90b2a5476))

- **release**: Adjust git push to use --all
  ([`442e478`](https://github.com/russoz/magorder/commit/442e478a0e1d66bde12d97c450051da7d92eb411))


## v0.5.0 (2022-10-07)

### Build System

- Tidy up setup.cfg
  ([`01b2eea`](https://github.com/russoz/magorder/commit/01b2eea8811fa6ff5ffdcd99d03f560350b99fa3))


## v0.4.0 (2022-10-07)

### Build System

- Add "build" to reqs
  ([`5cdf7a6`](https://github.com/russoz/magorder/commit/5cdf7a639bf2e6dcb6236806ac523b79a21bd614))


## v0.3.0 (2022-08-14)

### Continuous Integration

- **release**: Invoke deployment gods
  ([`a20ff1f`](https://github.com/russoz/magorder/commit/a20ff1fd39fcb8e3266aac5d8a97331eb922d702))


## v0.2.0 (2022-08-14)

- Initial Release
