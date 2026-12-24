[app]
title = SpongeBob Adventure
package.name = spongebobadventure
package.domain = org.rzlms

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,wav,mp3,ogg
source.exclude_dirs = .git,.github
source.exclude_patterns = __pycache__,*.pyc

version = 1.0
requirements = python3,pygame,cython

orientation = portrait
fullscreen = 1
android.accept_sdk_license = True
android.permissions = INTERNET
android.api = 36
android.minapi = 21
android.ndk_api = 21
android.archs = arm64-v8a,armeabi-v7a

[buildozer]
log_level = 2
