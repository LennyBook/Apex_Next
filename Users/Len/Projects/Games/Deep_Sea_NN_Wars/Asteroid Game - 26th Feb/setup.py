from setuptools import setup

APP = ['main.py']
DATA_FILES = [
    ('Sound', ['Sound']),
    ('Artwork', ['Artwork']),
]
OPTIONS = {
    'argv_emulation': True,
    'packages': ['pygame'],
    'iconfile': None,
    'plist': {
        'CFBundleName': 'Deep CNN Wars',
        'CFBundleShortVersionString': '1.0',
    }
}

setup(
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)