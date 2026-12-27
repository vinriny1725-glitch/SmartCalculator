[app]
title = Smart Calculator
package.name = smartcalculator
package.domain = com.achuboii
source.dir = .
source.include_exts = py,kv,png,jpg,atlas,json,txt
source.exclude_dirs = tests,__pycache__,.git
version = 1.0.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/icon.png
android.permissions =
android.api = 35
android.minapi = 24
p4a.branch = develop
android.archs = arm64-v8a
android.private_storage = True
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
