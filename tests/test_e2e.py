import os
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from shutil import copytree
from threading import Thread

import pytest
from playwright.sync_api import expect

from build import build
from excuse import excuses


@pytest.fixture(scope="module")
def site_url(tmp_path_factory):
    root = tmp_path_factory.mktemp("pages")
    # Serve under a subdirectory like a GitHub Pages project site.
    if "SITE_DIR" in os.environ:
        copytree(os.environ["SITE_DIR"], root / "project")
    else:
        build(root / "project")
    handler = partial(SimpleHTTPRequestHandler, directory=root)
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}/project/"
        finally:
            server.shutdown()
            thread.join()


def test_generate_and_restore_history(page, site_url):
    page.goto(site_url)
    heading = page.locator("h1")
    page.get_by_role("button", name="Generate excuse").click()
    expect(page.locator("h1.result")).to_be_visible()
    first = heading.text_content()
    assert first in excuses
    if len(set(excuses)) > 1:
        page.get_by_role("button", name="Another excuse").click()
        expect(heading).not_to_have_text(first)
        assert heading.text_content() in excuses
    page.locator("#history-button").click()
    page.locator("#recent button").last.click()
    expect(heading).to_have_text(first)
    expect(page.locator("#history")).not_to_be_visible()


def test_space_and_copy(page, site_url):
    page.context.grant_permissions(["clipboard-read", "clipboard-write"])
    page.goto(site_url)
    page.keyboard.press("Space")
    page.get_by_role("button", name="Copy excuse").click()
    expect(page.locator("#status")).to_have_text("Copied!")
    assert (
        page.evaluate("navigator.clipboard.readText()")
        == page.locator("h1").text_content()
    )
