"""Smoke tests for the offline examples. Requires Playwright and Chromium."""
from pathlib import Path
from os import environ
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parents[1]
examples = root / 'skills/impressive-ui/assets/examples.html'

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=environ.get('CHROMIUM_PATH'))
    for width in (320, 390, 768, 1440):
        page = browser.new_page(viewport={'width': width, 'height': 900},
                                reduced_motion='reduce', offline=True)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(examples.as_uri())
        def open_case(key):
            page.select_option('#picker', key)
            expect(page.locator('article:visible')).to_have_id(key)
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), key

        options = page.locator('#picker option').evaluate_all('els=>els.map(e=>e.value)')
        assert sorted(options) == sorted(p.stem[5:] for p in (examples.parents[1]/'references').glob('case-*.md'))
        for key in options:
            open_case(key)
        open_case('liner')
        page.click('#resume')
        expect(page.locator('#resume')).to_contain_text('Pause')
        page.click('#theme')
        expect(page.locator('#liner')).to_have_attribute('data-lu-theme','light')
        open_case('apple')
        page.click('#large')
        expect(page.locator('#order')).to_contain_text('A3')
        open_case('start')
        page.click('#begin')
        expect(page.locator('#step')).to_be_visible()
        open_case('errors')
        page.click('#save')
        expect(page.locator('#summary')).to_be_focused()
        page.locator('#summary a').first.click()
        expect(page.locator('#mail')).to_be_focused()
        page.fill('#mail','hello@example.org')
        page.click('#save')
        expect(page.locator('#saved')).to_contain_text('Saved')
        open_case('search')
        page.fill('#query','pier')
        page.check('#year')
        expect(page.locator('#results')).to_contain_text('No matches')
        page.click('#clear')
        expect(page.locator('#results')).to_contain_text('Pier')
        open_case('table')
        page.click('#sort')
        expect(page.locator('tbody tr:first-child')).to_contain_text('Orchid')
        open_case('data')
        page.select_option('#period','May')
        expect(page.locator('#value')).to_contain_text('22')
        open_case('checkout')
        page.check('#pickup')
        expect(page.locator('#method')).to_contain_text('desk')
        open_case('linear')
        page.locator('#linear summary').click()
        expect(page.locator('#fixes')).to_be_visible()
        open_case('controls')
        page.fill('#label','Hồ Chí Minh ' * 10)
        expect(page.locator('#sample')).to_contain_text('Hồ Chí Minh')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        page.click('#reset')
        expect(page.locator('#sample')).to_have_text('New collection')
        page.reload()
        expect(page.locator('article:visible')).to_have_id('controls')
        assert not errors, errors
        print(f'{width}px · {len(options)} examples OK')
        page.close()
    browser.close()
