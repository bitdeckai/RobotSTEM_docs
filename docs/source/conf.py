# Configuration file for the Sphinx documentation builder.

# -- Project information

project = 'RobotSTEM'
copyright = '2027, bitdeckai'
author = 'bitdeckai'

release = '0.2'
version = '0.2'

# -- General configuration

extensions = [
    'sphinx.ext.duration',
    'sphinx.ext.doctest',
    'sphinx.ext.intersphinx',
]

intersphinx_mapping = {
    'python': ('https://docs.python.org/3/', None),
    'sphinx': ('https://www.sphinx-doc.org/en/master/', None),
}
intersphinx_disabled_domains = ['std']

templates_path = ['_templates']
html_static_path = ['_static']
html_logo = '_static/shared/robotstem.svg'
html_favicon = '_static/shared/robotstem.svg'
language = 'zh_CN'

# -- Options for HTML output

html_theme = 'sphinx_rtd_theme'
html_theme_options = {
    'logo_only': False,
    'navigation_depth': 4,
    'collapse_navigation': False,
}

# -- Options for EPUB output
epub_show_urls = 'footnote'
