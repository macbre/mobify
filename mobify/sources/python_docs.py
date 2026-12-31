"""Individual pages of the Python documentation."""
from urllib.parse import urljoin, urlsplit

from mobify.errors import MobifyError
from mobify.source import MobifySource


class PythonDocsSource(MobifySource):
    """Use one documentation page as a chapter without the surrounding navigation."""

    @staticmethod
    def is_my_url(url):
        parsed = urlsplit(url)
        return parsed.scheme in ('http', 'https') and parsed.hostname == 'docs.python.org'

    def get_title(self):
        heading = self.xpath('//*[@role="main"]//h1')
        if heading is not None:
            return heading.text_content().rstrip('¶').strip()
        return self.get_node('//title') or self._url

    def get_author(self):
        author = self.xpath(
            '//*[@role="main"]//dt[normalize-space(text())="Author"]/following-sibling::dd[1]'
        )
        return author.text_content().strip() if author is not None else 'Python Software Foundation'

    def get_language(self):
        return self.get_node('//html', 'lang') or 'en'

    def get_html(self):
        main = self.xpath('//*[@role="main"]')
        if main is None:
            raise MobifyError(f'No Python documentation found at {self._url}')
        content = self.remove_nodes(main, ['.//a[@class="headerlink"]', './/script'])
        # Keep fragment links inside the chapter. Other pages are not bundled.
        for link in content.xpath('.//a[@href]'):
            href = link.get('href')
            if not href.startswith('#'):
                link.set('href', urljoin(self._url, href))
        return self.get_node_html(content)
