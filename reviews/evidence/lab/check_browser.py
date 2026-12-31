"""Check standalone exhibits in a local headless Chromium with networking disabled."""

from pathlib import Path
import sys, os
from playwright.sync_api import sync_playwright

html = Path(
    sys.argv[1]
    if len(sys.argv) > 1
    else Path(__file__).resolve().parent.parent / "Research_explorer.html"
).resolve()
shot_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else None
if shot_dir:
    shot_dir.mkdir(exist_ok=True, parents=True)
with sync_playwright() as pw:
    browser = pw.chromium.launch(
        executable_path=os.environ.get("CHROMIUM", "/usr/bin/chromium"),
        args=["--disable-dev-shm-usage"],
    )
    context = browser.new_context(offline=True)
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    contacts = []
    page.on(
        "request",
        lambda r: (
            contacts.append(r.url) if r.url.startswith(("http:", "https:")) else None
        ),
    )
    page.set_default_timeout(3000)
    page.set_content(html.read_text(encoding="utf-8"))
    assert not errors, errors

    def val(id):
        return page.locator("#" + id).inner_text()

    def click(id):
        page.locator("#" + id).click()

    def exhibit(s):
        page.locator('[data-page="' + s + '"]').click()

    def setval(id, s):
        page.select_option("#" + id, s)

    def overflow():
        return page.evaluate(
            "()=>document.documentElement.scrollWidth>window.innerWidth"
        )

    def shot(name):
        assert not overflow(), name
        if shot_dir:
            page.screenshot(path=str(shot_dir / (name + ".png")), full_page=True)

    assert val("pairCalc") == "26.62 million" and "2.68" in val("pairDiff")
    assert "changes." in val("benchResult")
    exhibit("hearing")
    assert "+9.77" in val("delta") and "101" in val("added")
    assert "−23.47" in val("boundsText")
    for w in [1280, 390, 320]:
        page.set_viewport_size({"width": w, "height": 890})
        exhibit("national")
        click("resetAll")
        shot("national" + str(w))
        setval("pairName", "CHCCOPD3")
        assert val("pairFits").startswith("Yes")
        setval("pairName", "CHCKDNY2")
        assert val("pairFits").startswith("No")
        setval("pairTol", "wide_valid_fits")
        assert val("pairFits").startswith("Yes")
        click("resetAll")
        result = page.evaluate("""()=>{
          let fail=[],total=0,changes=0;
          for(let z of D.checks){
             el("pairName").value=z.field;el("pairFrame").value=z.frame;
             for(let t of ["valid_fits","wide_valid_fits"]){
                el("pairTol").value=t;countPair();
                if(+el("pairFits").textContent.startsWith("Yes")!==+z[t]||Math.abs(parseFloat(el("pairCalc").textContent)-(+z.pct_times_valid_m))>.0051||el("national").innerText.includes("NaN")||document.documentElement.scrollWidth>innerWidth) fail.push(z.field+z.frame);total++;
             }
          }
          for(let x of D.versions){
             el("benchYear").value=x.survey;el("benchMeasure").value=x.field;
             for(let t of ["Female","Male"]){
               el("benchGroup").value=t;bench();
               let c=(+x[t.toLowerCase()]>+x.pool)!==(+x[t.toLowerCase()]>+x.headline);
               if(c!==el("benchResult").textContent.startsWith("The comparison changes")||document.documentElement.scrollWidth>innerWidth)fail.push(x.field+x.survey);
               changes+=c;total++
             }
          }
          return [total,changes,fail.slice(0,4)]
        }""")
        assert result == [174, 8, []], result
        click("resetAll")
        exhibit("hearing")
        shot("hearing" + str(w))
        for g in ["35", "20"]:
            setval("grade", g)
            for r in ["strict", "reconstruct", "strict_outside_666_ok"]:
                setval("rule", r)
                for a in ["0", "1"]:
                    setval("mix", a)
                    assert (
                        not overflow()
                        and "undefined" not in val("hearing")
                        and "NaN" not in val("hearing")
                    )
                    if r == "strict" and a == "1":
                        assert ("3.88" if g == "20" else "6.45") in val("declineCI")
                    if r == "strict_outside_666_ok":
                        assert "0.00" in val("delta") and "same people" in val("ci")
                    for i in range(8):
                        page.select_option("#cap", index=i)
                        assert "NaN" not in val("capEffect") and "NaN" not in val(
                            "capCI"
                        )
                        if g == "35" and i == 2:
                            assert ("1.00" if a == "0" else "0.91") in val("capEffect")
        for t, high in [
            ("complete", "−4.01"),
            ("complete_or_partial", "+0.72"),
            ("all_mec", "+7.99"),
        ]:
            setval("target", t)
            click("worst")
            assert high in val("hypothesis"), val("hypothesis")
            click("best")
            assert "−" in val("hypothesis")
        click("resetAll")
        exhibit("states")
        assert "+0.558" in val("frameGap")
        shot("states" + str(w))
        for i in range(5):
            page.select_option("#measure", index=i)
            for j in range(3):
                page.select_option("#std", index=j)
                assert (
                    not overflow()
                    and "undefined" not in val("states")
                    and "NaN" not in val("states")
                )
                if i == 0 and j == 1:
                    assert "+0.585" in val("frameGap")
        for k in range(3):
            page.select_option("#ageRef", index=k)
            assert ("+0.752", "+0.921", "+0.789")[k] in val("tipping")
            for v in [-1, 0, 1]:
                page.locator('[data-rise="' + str(v) + '"]').click()
                assert "NaN" not in val("flipMeter")
                if k == 0 and v == 1:
                    assert "+0.039" in val("flipMeter")
        click("resetAll")
        exhibit("areas")
        assert "24.0%" == val("mid")
        shot("places" + str(w))
        for code, value in [
            ("48297", "23.95%"),
            ("24027", "5.1%"),
            ("02013", "15.9%"),
            ("24005", "8.7%"),
        ]:
            page.locator('[data-geo="' + code + '"]').click()
            assert val("mid") == value, (code, val("mid"))
            assert not overflow()
        assert "10.96%" in val("fipsTable")
        shot("baltimore" + str(w))
        page.fill("#q", "nothing 2342323")
        assert page.is_visible("#noArea")
        page.fill("#q", "Stewart GA")
        assert val("mid") == "24.0%"
        click("resetAll")
        exhibit("budget")
        assert "786,632" in val("net")
        shot("costs" + str(w))
        for i in range(8):
            page.select_option("#scenario", index=i)
            assert not overflow() and "NaN" not in val("budget")
            if i == 2:
                assert "84,606" in val("net")
        click("resetAll")
    exhibit("areas")
    result = page.evaluate("""()=>{
       let fail=[],pooled=0;
       let options=Array.from(el('choose').options);
       if(options.length!==D.areas.length)throw Error("Incomplete dropdown");
       for(let i=0;i<D.areas.length;i++){
          let r=D.areas[i];el('choose').replaceChildren(options[i]);area();
          let reference=Math.round((r[4]+r[5])*50)/100;
          if(parseFloat(el('mid').textContent)!==reference||el('ruler').innerHTML.includes('NaN')||el("areaName").textContent!==r[0]+", "+r[1])fail.push(i);
          if(!el('ambiguity').hidden)pooled++;
       }
       return [D.areas.length,pooled,fail.slice(0,3)]
    }""")
    print("All name groups, pooled names, mismatch indexes:", result)
    assert result == [2950, 6, []]
    assert not contacts and not errors, (contacts, errors)
    print(
        "Passed 3 viewport widths, 84 count settings, 90 subgroup comparisons, 12 hearing settings, 8 range screens, 15 survey comparisons, 3 missing-state references, 3 denominator controls, 8 model scenarios, geographic search and examples."
    )
    print("No network calls or runtime errors.", browser.version)
    browser.close()
