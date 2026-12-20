"""Smoke tests for the offline examples. Requires Playwright and Chromium."""
from pathlib import Path
import re
from os import environ
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parents[1]
examples = root / 'skills/impressive-ui/assets/examples.html'

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=environ.get('CHROMIUM_PATH'))
    probe = (examples.parents[1] / 'scripts/inspect-ui.js').read_text(encoding='utf8')
    probe_page = browser.new_page(viewport={'width':320, 'height':640}, offline=True)
    probe_page.set_content("""
        <style>body{margin:0} .wide{width:500px} .scroll{overflow-x:auto}</style>
        <div class=wide>PRIVATE_TEXT</div>
        <div class=scroll><div class=wide>Child</div></div>
        <button hidden></button><button></button>
        <button aria-label="PRIVATE_TEXT"></button>
        <label>Address<input value="PRIVATE_TEXT"></label>
        <input aria-labelledby="missing">
        <img width="24" height="24"><img width="24" height="24" alt=""><input type="hidden">
        <button style="width:60px;overflow:hidden;white-space:nowrap">A much longer label</button>
    """)
    before = probe_page.content()
    report = probe_page.evaluate(probe)
    assert probe_page.content() == before and 'PRIVATE_TEXT' not in str(report)
    assert report['overflowPx'] == 180, report
    assert report['counts'] == {'outsideViewport':1, 'nameToCheck':2,
                                'missingAlt':1, 'clippedLabel':1}, report
    probe_page.set_content('<div style="overflow:auto"><div style="width:700px">ok</div></div>')
    assert not any(probe_page.evaluate(probe)['counts'].values())
    recipes = (examples.parents[1] / 'references/patterns.md').read_text(encoding='utf8')
    def snippet(language):
        return re.search(r'```' + language + r'\n(.*?)```', recipes, re.S)[1]

    probe_page.set_viewport_size({'width': 280, 'height': 600})
    probe_page.set_content('<style>' + snippet('css') + '</style>' + snippet('html'))
    probe_page.locator('h2').evaluate('(el) => el.textContent = "X".repeat(120)')
    probe_page.locator('button').last.evaluate('(el) => el.textContent = "Y".repeat(50)')
    assert not probe_page.evaluate(probe)['overflowPx']
    search = snippet('js').removeprefix('export ')
    states = probe_page.evaluate('async () => {' + search + '''
        const pending = {}, seen = [];
        const api = createSearch(q => new Promise((ok, fail) => pending[q] = {ok, fail}),
          view => seen.push([view.query, view.state]));
        const old = api.run('old'), newer = api.run('new');
        pending.new.ok([1]);
        await newer;
        pending.old.ok([]);
        await old;
        const late = api.run('late'), empty = api.run('empty');
        pending.empty.ok([]);
        await empty;
        pending.late.fail(new Error('late'));
        await late;
        const error = api.run('offline');
        pending.offline.fail(new Error('offline'));
        await error;
        const left = api.run('left');
        api.dispose();
        pending.left.ok([1]);
        await left;
        return seen.filter(([, state]) => state !== 'pending');
    }''')
    assert states == [['new','ready'], ['empty','empty'], ['offline','failed']], states
    print('Toolbar and asynchronous search recipes OK')
    probe_page.close()
    print('Read-only diagnostic fixtures OK')
    for width in (320, 390, 768, 1440):
        page = browser.new_page(viewport={'width': width, 'height': 900},
                                reduced_motion='reduce', offline=True)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(examples.as_uri())
        def open_case(key):
            page.select_option('#picker', key)
            expect(page.locator('article:visible')).to_have_id(key)
            report = page.evaluate(probe)
            assert not report['overflowPx'] and not any(report['counts'].values()), (key, report)
            assert page.locator('#study').get_attribute('href') == f'../references/case-{key}.md'

        options = page.locator('#picker option').evaluate_all('els=>els.map(e=>e.value)')
        assert sorted(options) == sorted(p.stem[5:] for p in (examples.parents[1]/'references').glob('case-*.md'))
        for key in options:
            open_case(key)
        page.click('#next')
        expect(page.locator('#picker')).to_have_value('liner')
        page.click('#prev')
        expect(page.locator('#picker')).to_have_value('navigation')
        page.go_back()
        expect(page.locator('#picker')).to_have_value('liner')
        open_case('landing')
        page.fill('#headline', 'New   studio hours!')
        expect(page.locator('#slug')).to_have_text('new-studio-hours')
        page.fill('#headline', '   ')
        expect(page.locator('#slug')).to_have_text('Enter a title')
        page.fill('#headline', 'Thành phố  Hồ Chí Minh')
        expect(page.locator('#slug')).to_have_text('thành-phố-hồ-chí-minh')
        page.fill('#headline', 'x'*160)
        assert not page.evaluate(probe)['overflowPx']
        page.click('#resetTitle')
        expect(page.locator('#slug')).to_have_text('new-studio-hours')
        open_case('commands')
        page.locator('#launch').press('Enter')
        expect(page.locator('#findCommand')).to_be_focused()
        assert not any(page.evaluate(probe)['counts'].values())
        page.fill('#findCommand', 'nonsense')
        expect(page.locator('#emptyCommands')).to_be_visible()
        page.keyboard.press('Escape')
        expect(page.locator('#launch')).to_be_focused()
        page.locator('#launch').press('Enter')
        page.fill('#findCommand','compact')
        page.keyboard.press('Tab')
        page.keyboard.press('Enter')
        expect(page.locator('#currentDensity')).to_have_text('Compact')
        expect(page.locator('#launch')).to_be_focused()
        open_case('navigation')
        page.locator('#browse').press('Enter')
        page.keyboard.press('Tab')
        expect(page.locator('#destinations a').first).to_be_focused()
        page.keyboard.press('Escape')
        expect(page.locator('#browse')).to_be_focused()
        expect(page.locator('#destinations')).to_be_hidden()
        page.click('#browse')
        page.locator('#destinations a').first.click()
        expect(page.locator('#picker')).to_have_value('liner')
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
