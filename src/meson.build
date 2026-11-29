pkgdatadir = get_option('prefix') / get_option('datadir') / meson.project_name()
moduledir = pkgdatadir / 'lexicon'
gnome = import('gnome')

gnome.compile_resources('lexicon',
  'lexicon.gresource.xml',
  gresource_bundle: true,
  install: true,
  install_dir: pkgdatadir,
)

python = import('python')

conf = configuration_data()
conf.set('PYTHON', python.find_installation('python3').full_path())
conf.set('VERSION', meson.project_version())
conf.set('localedir', get_option('prefix') / get_option('localedir'))
conf.set('pkgdatadir', pkgdatadir)

configure_file(
  input: 'lexicon.in',
  output: 'lexicon',
  configuration: conf,
  install: true,
  install_dir: get_option('bindir'),
  install_mode: 'rwxr-xr-x'
)

lexicon_sources = [
  '__init__.py',
  'main.py',
  'window.py',
  'database.py',
]

install_data(lexicon_sources, install_dir: moduledir)
