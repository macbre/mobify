from mobify.source import MobifySource
from mobify.sources import PythonDocsSource


def test_python_docs_page():
    url = 'https://docs.python.org/3/whatsnew/3.0.html'
    assert isinstance(MobifySource.find_source_for_url(url), PythonDocsSource)
    source = PythonDocsSource(url, content='''
        <html lang="en"><body>
        <nav>Next chapter</nav>
        <div role="main"><section>
          <h1>Changes in <code>Python</code><a class="headerlink" href="#title">¶</a></h1>
          <dl><dt>Author<span>:</span></dt><dd><p>Example Author</p></dd></dl>
          <pre>print(1)</pre>
          <a href="../library/index.html">Library</a>
          <a href="#title">Top</a>
        </section></div>
        </body></html>''')

    assert source.get_title() == 'Changes in Python'
    assert source.get_author() == 'Example Author'
    assert source.get_language() == 'en'
    content = source.get_html()
    assert '<pre>print(1)</pre>' in content
    assert 'Next chapter' not in content
    assert 'headerlink' not in content
    assert 'href="https://docs.python.org/3/library/index.html"' in content
    assert 'href="#title"' in content
    assert source.get_html() == content


def test_localized_python_docs():
    source = PythonDocsSource(
        'https://docs.python.org/fr/3/howto/pyporting.html',
        content='<html lang="fr"><div role="main"><h1>Portage</h1></div></html>'
    )
    assert source.get_language() == 'fr'
    assert source.get_author() == 'Python Software Foundation'


def test_python_docs_host_matching():
    assert not PythonDocsSource.is_my_url('https://docs.python.org.example.net/3/')
    assert not PythonDocsSource.is_my_url('https://example.net/docs.python.org/')
