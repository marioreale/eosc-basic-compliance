# eosc-basic-compliance

Checks EOSC Node Landing Pages against the **Node Landing Page Verification
Checklist v3.2** (28 September 2026). One result per checklist point, per node.

**Deliberately light on the nodes' websites.** Each landing page is loaded once in
a headless browser. The tool then follows **at most one level** of links, and only
links that can actually settle a checklist point — a policy, a contact page, an
about page. Everything else is left alone. Across the thirteen nodes assessed on
28 September 2026 that was **31 extra requests** at the default depth of 1,
spaced 1.2 s apart, with `robots.txt` honoured per host. Evidence is saved to disk and every check reads only that
saved evidence, so re-running the rules costs nothing.

Set `--depth 0` for the strict one-request-per-node behaviour, or `--depth 2` to
follow one further hop under a fixed budget.

👉 **[Installation, configuration and run guide](docs/GUIDE.md)** — start here if
you want to install and run it yourself.
([Word](docs/eosc-basic-compliance-guide.docx) · [PDF](docs/eosc-basic-compliance-guide.pdf))

👉 **[`Linux-macOS-installer-runner.sh`](Linux-macOS-installer-runner.sh)** — one script that
clones the repository, verifies the installation, installs Chromium and runs the
checker (see [Usage](#usage)).

👉 **[Test suite and configuration overview](docs/TEST-SUITE.md)** — what the 506
tests cover, every configuration option, the defects that earned a regression
test, and what the published figures do and do not say.
([Word](docs/eosc-basic-compliance-testsuite.docx) · [PDF](docs/eosc-basic-compliance-testsuite.pdf))

👉 **[Analysis workflow](docs/ANALYSIS-WORKFLOW.md)** — what the tool does once
running, step by step: the collection sequence, the evidence model, and the exact
conditions behind each of the ten checklist points.
([Word](docs/eosc-basic-compliance-analysis-workflow.docx) · [PDF](docs/eosc-basic-compliance-analysis-workflow.pdf))

The Word and PDF copies are built from the Markdown guides committed with them.
The Markdown is the source, so if the two differ, the Markdown is current.

👉 **[Latest results](results/results.md)** · [browsable HTML report](results/index.html)
· [checklist v3.2 explained](results/checklist-v3.2.html)
· **[online on GitHub Pages](https://marioreale.github.io/eosc-basic-compliance/)**
(the same `results/` folder, deployed by the `pages` workflow on every push to `main`)

## What it found

> **The published report is run `web-51`, collected at `--depth 2`; two of its
> cells carry a maintainer determination, the rest has not been reviewed yet.** It was collected on 17 December 2026 between 19:14 and
> 19:26 CET by the GitHub workflow ([run 50123453524](https://github.com/marioreale/eosc-basic-compliance/actions/runs/50123453524), commit `80f19f8`), from all
> **twenty** configured nodes, under the **re-issued checklist v3.2**, with the
> twenty-name approved list (SHA-256 `8e6e0cdc…`). At depth 2 the tally is
> **104 PASS, 4 FAIL, 82 review, 10 FIREWALL, 0 ERROR** (103 / 4 / 83 / 10 / 0 at
> depth 1), after the maintainer determination below; the tool's own tally was
> 102 / 6 / 82 / 10 / 0 (101 / 6 / 83 / 10 / 0). 143 page requests (20 + 84 + 39;
> budget 39 of 60).
>
> **Maintainer determination, 17 December 2026: EOSC Node Latvia 5b and 5c are
> PASS** (the tool said FAIL). The landing page links its resource
> "DataverseLV" (`https://dv.dataverse.lv/`), whose "Terms of Use" link leads
> to the [DataverseLV Terms of Use](https://dataverse.lv/en/lietosanas-noteikumi/)
> (HTTP 200, in English): the rules for using the repository, the users' rights
> and obligations, and the access conditions and levels (open, restricted,
> closed). One document serving as both AUP and UAP is allowed by v3.2. The tool
> missed it because it does not follow links to a node's resources, and the
> policy is two hops from the landing page. The determination is recorded in
> [`reviews.yaml`](reviews.yaml) and applied at assessment time; the tool's
> verdict is kept beside it (`automated_verdict`) and every report marks the two
> cells with ✎ (see [Maintainer determinations](docs/GUIDE.md#maintainer-determinations)).
> Only DataverseLV's policy was checked: whether every other Node Exchange
> resource the page presents (RSU Dataverse, the FileSender and Nextcloud demos)
> has one too remains to be confirmed.
>
> **EOSC Node Switzerland was added on 17 December 2026** (`eosc-ch`, landing
> page `https://eosc.ch/`, approved name "EOSC Node | Switzerland", EOSC page
> `eosc-node-switzerland`, commit `80f19f8`), and `web-51` is its first run:
> **2 PASS** (1, 7), **1 FAIL** (4) and **7 review** (1R, 2, 3, 5a, 5b, 5c, 6),
> the same at both depths. Point 4 fails because the landing page links nowhere
> on eosc.eu, although its dedicated page exists there. Its "User access policy"
> page reads only "This page is being prepared." (47 characters), so 5c is
> review; 5b is review because the page links that UAP but no AUP, and v3.2 allows
> one document for both; its contact page gives a mailbox but names no helpdesk,
> so 6 is review. Its page writes "EOSC Node Switzerland", which matches its
> approved name.
>
> **What changed against `web-50`**, the same at both depths:
>
> - **EOSC Node Latvia was served for the first time** (`https://eosc.lv/en/`,
>   HTTP 200). In every published run since it was added, `web-36` to `web-50`,
>   it had answered with the Cloudflare challenge (HTTP 403) and was
>   <img src="results/firewall-icon.png" alt="" height="16"> FIREWALL. Its ten cells are now **4 PASS** (1, 4, 6, 7), **4 review**
>   (1R, 2, 3, 5a) and **2 FAIL** (5b, 5c: no pointer to an AUP or a UAP on the
>   landing page or on the two pages it links to that the tool read). Its page
>   writes "EOSC Node Latvia", which matches its approved name. 5b and 5c are
>   PASS by maintainer determination (above).
> - **BBMRI-ERIC 5c, review to PASS**: a page linked from its landing page
>   ("Find Services") links BBMRI-ERIC's policy for access to and sharing of
>   biological samples and data, which was fetched and read as a User Access Policy.
> - **Scholarly Commons 6, review to PASS**: its landing page now links "Helpdesk".
> - **GÉANT is still <img src="results/firewall-icon.png" alt="" height="16"> FIREWALL** (HTTP 403, Cloudflare); its
>   ten cells are the only FIREWALL cells left.
>
> Every other verdict and message is as in `web-50`. The four FAILs are Germany
> 5b, 5c and 6, and Switzerland 4 (the tool's own six included Latvia 5b and 5c). Fourteen nodes now match an
> approved name (twelve in `web-50`): Latvia and Switzerland are the two new ones.
>
> Run `web-50` (10 December 2026, [run 48602913128](https://github.com/marioreale/eosc-basic-compliance/actions/runs/48602913128), commit `f3621eb`,
> nineteen nodes: 94 / 3 / 73 / 20 FIREWALL / 0 ERROR) was the first with ENVRI,
> added that day: 6 PASS (1, 4, 5b, 5c, 6, 7) and 4 review (1R, 2, 3, 5a). ENVRI
> hit the workflow's 300 s per-node limit, so it was collected again on its own
> with `run --update-results-for-node envri --depth 2 --node-timeout 600` and the
> report rebuilt offline with `assess --run web-50`. The other eighteen nodes were
> as in `web-49`.
>
> Run `web-49` (8 December 2026, [run 48004641644](https://github.com/marioreale/eosc-basic-compliance/actions/runs/48004641644), commit `d6cce27`,
> eighteen nodes: 88 / 3 / 69 / 20 FIREWALL / 0 ERROR) had no change against
> `web-48`.
>
> Run `web-48` (3 December 2026, [run 47146611315](https://github.com/marioreale/eosc-basic-compliance/actions/runs/47146611315)) had the same tally.
> **Two cells changed against `web-47`**, at both depths, both METROFOOD-RI's,
> because its landing page changed. It now links its dedicated page on eosc.eu
> ("View the dedicated Node Page on eosc.eu"), so **point 4 is PASS** (it was
> FAIL), and it links an "Acceptable Use Policy" and a "User Access Policy" as
> DOCX drafts (`METROFOOD-RI_EOSC_Node_AUP_DraftB.docx`, `…_UAP_DraftA.docx`),
> so **5c is PASS** (it was review) and 5b stays PASS, now on the landing page's
> own link rather than the staging catalogue's "Terms of use". The tool does not
> download DOCX files: both are pointers, not verified documents, and their
> "Draft" status is for a reviewer to weigh. Two messages on point 3 changed
> with no verdict change: METROFOOD-RI's page body now writes "EOSC Node |
> METROFOOD-RI" and European DTO's "EOSC Node European DTO", so eleven nodes
> match an approved name (nine in `web-47`). Latvia and GÉANT are still
> <img src="results/firewall-icon.png" alt="" height="16"> `FIREWALL`
> (`HTTP 403`, Cloudflare). The three FAILs are EOSC Node Germany 5b, 5c and 6
> (a "Coming soon" placeholder).
>
> The previous published run, `web-47` ([run 44935982407](https://github.com/marioreale/eosc-basic-compliance/actions/runs/44935982407), 21 November, commit `0ed8bff`:
> 86 / 4 / 70 / 20 FIREWALL / 0 ERROR), is in the git history at `f85555a`.
>
> **`web-47` against `web-45`.** Ten cells changed, at both depths, all GÉANT's:
> GÉANT was behind the Cloudflare challenge again (`HTTP 403`, "Performing
> security verification"), so its 5 PASS and 5 review of `web-45` became
> `FIREWALL`. An earlier run the same evening, `web-46` ([run 44934649253](https://github.com/marioreale/eosc-basic-compliance/actions/runs/44934649253)),
> had exactly the same verdicts and was not published.
>
> **Correction, 21 November 2026: Scholarly Commons' 5b and 5c FAILs were false
> negatives** (in `web-42` to `web-44`, and most likely in `web-37` to `web-40`
> too). Each of its pages shows its content in a same-site embedded frame
> (a Joomla article, `/pages/?option=com_content&view=article&id=N&tmpl=yootheme`),
> and the tool read only the outer page, so its "About", "Terms & Policies" and
> "Contact" pages all looked like the landing page. The Terms & Policies frame
> holds an "Acceptable Use Policy and Conditions of Use" and a "User Access
> Policy" (both Version 1.0, 19 October 2026). **The tool was fixed in commit
> `d5db2cf`**: it now reads up to three visible same-site frames on every page it
> renders (the crawl note says "4 page(s) read with the content of a same-site
> embedded frame"). In `web-45` and `web-47` to `web-49` 5b passes through the contact page's
> "Acceptable Use Policy" link to `/terms-and-policies`; 5c is review, because
> the UAP is a section of that same page, reached only by in-page `#` links that
> the tool does not follow, so the single-document rule keeps a reviewer in the
> loop. Point 6 is still review, now on a page the tool did read: the contact
> page is a form and names no helpdesk.
>
> The previous published run, `web-45` ([run 44908150417](https://github.com/marioreale/eosc-basic-compliance/actions/runs/44908150417), 21 November, commit `d5db2cf`:
> 91 / 4 / 75 / 10 FIREWALL / 0 ERROR), is in the git history at `0ed8bff`.
>
> **`web-45` against `web-44`.** **Twelve cells changed**, at both depths. **Scholarly
> Commons 5b is now PASS and 5c review** (both FAIL before), the correction of a
> tool error (below). **GÉANT was served again** (`HTTP 200`, no Cloudflare
> challenge, for the first time since `web-34`): its ten cells went from <img src="results/firewall-icon.png" alt="" height="16">
> `FIREWALL` to 5 PASS (points 1, 4, 5b, 6 and 7) and 5 review (1R, 2, 3, 5a and
> 5c). Its address now redirects to `https://geant.org/projects/geant-eosc-node/`;
> 5b passes on the linked "GÉANT Node Acceptable Use Policy" page, read; 5c is
> review because no separate User Access Policy is linked and v3.2 allows one
> document for both; 6 passes on its contact page. GÉANT may be behind the
> challenge again in a later run. Latvia is still `FIREWALL`. 143 page requests
> (18 + 80 + 45; budget 45 of 60). The four FAILs left are EOSC Node Germany 5b,
> 5c and 6 (a "Coming soon" placeholder) and METROFOOD-RI 4.
>
> The previous published run, `web-44` ([run 44885336959](https://github.com/marioreale/eosc-basic-compliance/actions/runs/44885336959), 21 November, commit `65b7c4f`:
> 85 / 6 / 69 / 20 FIREWALL / 0 ERROR), is in the git history at `d5db2cf`.
>
> **`web-44` against `web-43`.** **Five cells changed**, at both depths, all FAIL before:
> **Life Sciences Connect 5b, 5c and 6 are now PASS** and **METROFOOD-RI 5b is
> PASS and 5c review**. The Life Sciences Connect cells are the correction of a
> tool error: its "AUP and UAP" footer item and "Contact Us" menu item have no
> link address and navigate by script, and since commit `65b7c4f` the tool clicks
> such items (all four clicks opened a page: `/about`, `/contact-information`,
> `/catalogue`, `/aup-and-uap`), reads the policy page, and counts the
> `help@eosc-lifesciences-connect.eu` address on the contact page as a helpdesk.
> In `web-43` and before these three FAILs were false negatives. METROFOOD-RI's
> change comes from the new render wait: its service catalogue
> (`catalogues.staging.metrofood-services.eu`), empty in `web-43`, was now read,
> and its "Terms of use" page, one hop further, is taken as an Acceptable Use
> Policy (5b) and, as AUP and UAP may be one document, 5c is review. A reviewer
> should confirm that a staging catalogue's terms are the node's AUP. EOSC
> Poland's software search page, also read in full for the first time (8512
> characters, 1858 before), changed no verdict. 127 page requests (18 + 72 +
> 37; budget 37 of 60).
>
> The previous published run, `web-43` ([run 44882165868](https://github.com/marioreale/eosc-basic-compliance/actions/runs/44882165868), 21 November, commit `05b8500`:
> 81 / 11 / 68 / 20 FIREWALL / 0 ERROR), is in the git history at `65b7c4f`.
>
> **Correction, 21 November 2026 (afternoon): Scholarly Commons' 5b and 5c FAILs
> are false negatives**, and the cause given for them below is wrong. Every page of
> the node draws only its menu, footer and cookie dialog itself and loads its
> content into a same-site embedded frame (a Joomla article at
> `/pages/?option=com_content&…`); the tool read only the outer page, so it was
> not a timing problem and waiting longer would not have helped. Read in a
> browser, the "Terms & Policies" frame publishes an "Acceptable Use Policy and
> Conditions of Use" and a "User Access Policy" (both Version 1.0, 19 October
> 2026). Since this correction the tool also reads visible same-site frames (see
> "Same-site embedded frames" in the [test-suite overview](docs/TEST-SUITE.md));
> a trial collection of this node on 21 November 2026 scores 5b `PASS` and 5c
> review (the UAP is a section of the same page, reached only by in-page links,
> so the single-document rule keeps a reviewer in the loop). Its points 2, 3, 5a
> and 6 also rested on text the tool had not seen.
>
> **Correction, 21 November 2026: Life Sciences Connect's 5b, 5c and 6 FAILs
> were false negatives** (in `web-43`, and in `web-42` and earlier). The node does
> publish both policies: its footer item "AUP and UAP" opens
> [`/aup-and-uap`](https://eosc-lifesciences-connect.eu/aup-and-uap), headed
> "Life Sciences Connect – Acceptable Use Policy" and further down "Life
> Sciences Connect – User Access Policy"; and its "Contact Us" menu item opens
> `/contact-information`, which gives `help@eosc-lifesciences-connect.eu`. The
> site is a JavaScript application: the footer item is an `<a>` with no `href`
> and the menu item a `<span>`, and the address changes only on a click. The tool
> read links from `a[href]` only, so it saw the words "AUP and UAP" in the page
> text but no link, and scored "named but not linked". **The tool was fixed in
> commit `65b7c4f`** (see "Clickable items without a link address" in the
> [test-suite overview](docs/TEST-SUITE.md)), and `web-44` scores 5b, 5c and 6
> `PASS`.
>
> **`web-43` against `web-42`.** **Nothing: all 180 cells are the same at
> both depths, every node read the same linked pages with the same HTTP
> statuses (122 page requests), and no verdict, message or evidence line
> differs.** The Scholarly Commons point 6 review and 5b and 5c FAILs rested on
> frame content the tool had not read (corrected in `web-45`, above).
>
> The previous published run, `web-42` ([run 44753632474](https://github.com/marioreale/eosc-basic-compliance/actions/runs/44753632474), 20 November,
> commit `1163f08`: 81 / 11 / 68 / 20 FIREWALL / 0 ERROR), is in the git history
> at `05b8500`.
>
> **`web-42` against `web-40`.** **One cell: Scholarly Commons point 6
> went from PASS to review**, at both depths. The node changed its page: "Contact
> the Node team" now links its own `/contact` page instead of
> `https://www.openaire.eu/helpdesk`. The tool followed it (HTTP 200), but the
> text it captured is exactly the landing page's (2307 characters, like its
> "About" and "Terms & Policies" pages), because the JavaScript application had
> not yet drawn the new page. So this review, like the 5b and 5c FAILs below,
> rests on a page the tool never actually read. The same page now shows a
> **Login** button and a new cookie banner, and its main text is 2307 characters
> (was 945, when a cookie overlay dominated it); the tool read 4 linked pages on
> it (3 in `web-40`), so 122 page requests were made (18 + 69 + 35). EOSC
> Finland's menu item "EOSC login" now reads "EOSC AAI" (text lengths moved by
> two characters). **No cell of the other seventeen nodes changed**; Latvia and
> GÉANT are still `FIREWALL` (HTTP 403, Cloudflare).
>
> The previous published run, `web-40` ([run 44286806986](https://github.com/marioreale/eosc-basic-compliance/actions/runs/44286806986), 18 November,
> commit `d9e35f9`: 82 / 11 / 67 / 20 FIREWALL / 0 ERROR), is in the git history
> at `1163f08`. Run `web-41` ([run 44291752754](https://github.com/marioreale/eosc-basic-compliance/actions/runs/44291752754), 18 November, commit `345b072`) was
> collected but not published, by choice.
>
> **`web-40` against `web-39`.** Nothing in the verdicts: all 180 cells were the
> same at both depths, and every node read the same linked pages with the same
> HTTP statuses (121 page requests). Only the rendered text length of Data
> Terra's and EOSC Finland's landing pages moved.
>
> The previous published run, `web-39` ([run 44128153077](https://github.com/marioreale/eosc-basic-compliance/actions/runs/44128153077), 17 November,
> commit `f02b9cb`: 82 / 11 / 67 / 20 FIREWALL / 0 ERROR), is in the git history
> at `d9e35f9`.
>
> **`web-39` against `web-38`.** Only **Life Sciences Connect**, whose
> landing page timed out in `web-38`: it answered this time and has the same
> verdicts as in `web-37` (3 PASS: 1, 4, 7; 4 review; 3 FAIL: 5b, 5c, 6, with 6
> still a documented false negative). Its page now has a new layout, and the tool
> captured six links on it (two in `web-37`). **No cell of the other seventeen
> nodes changed.** METROFOOD-RI keeps its three FAILs (4, 5b, 5c); Latvia and
> GÉANT are still `FIREWALL` on all ten points.
>
> The previous published run, `web-38` ([run 43945817292](https://github.com/marioreale/eosc-basic-compliance/actions/runs/43945817292), 16 November,
> commit `403e185`: 79 / 8 / 63 / 20 FIREWALL / 10 ERROR, the first with
> METROFOOD-RI and without EBRAINS-RI, Life Sciences Connect timed out), is in
> the git history at `f02b9cb`.
>
> **Node list changed on 16 November 2026** (commit `403e185`). **EBRAINS-RI**
> was removed from `nodes.yaml`, the shipped default copy and both approved-name
> lists (its name "EOSC Node | EBRAINS RI" dropped), and its evidence was removed
> from `results/evidence/`; its results up to `web-37` remain in the git history.
> **METROFOOD-RI** was added (`metrofood-ri`, landing page
> `https://services.metrofood-services.eu/eosc`, approved name
> "EOSC Node | METROFOOD-RI", EOSC page `eosc-node-metrofood-ri`).
>
> **`web-38` against `web-37`.**
> - **METROFOOD-RI** (new) had 3 PASS (1, 6, 7), 4 review (1R, 2, 3, 5a) and
>   3 FAIL (4, 5b, 5c). Point 4 fails because the page links EOSC Beyond but not
>   `eosc.eu`. 5b and 5c fail because its "Acceptable Use Policy" and "User
>   Access Policy" links are placeholders (`#TODO-acceptable-use-policy`,
>   `#TODO-user-access-policy`). Point 3 is review because the page does not
>   write the approved name, and its EOSC logo image did not load in the
>   screenshot.
> - **Life Sciences Connect** was `ERROR` on all ten points: its landing page did
>   not load within 45 s (`TimeoutError`), and its `robots.txt` was unreachable
>   too. Its last complete evidence is `web-37` (3 PASS, 3 FAIL, 4 review), in the
>   git history at `403e185`; it answered again in `web-39`.
> - **No cell of the other sixteen nodes changed.** **EOSC Node Latvia** and
>   **GÉANT** are still `FIREWALL` on all ten points (Cloudflare's challenge,
>   `HTTP 403`).
>
> ⚠️ **The Scholarly Commons 5b and 5c FAILs are unreliable and should not be
> quoted.** The two linked pages the tool read for them, "Terms & Policies"
> (`/terms-and-policies`) and "About", came back with exactly the landing page's
> text: the browser tab had taken the new title ("Terms & Policies | EOSC
> Scholarly Commons Node"), but the JavaScript application had not yet replaced
> the content when the page was captured. So the tool never saw the Terms &
> Policies page, and "no policy found" says nothing about it. A reviewer should
> open the page in a browser before deciding 5b and 5c.
>
> The previous published run, `web-37` ([run 43085726876](https://github.com/marioreale/eosc-basic-compliance/actions/runs/43085726876), 11 November,
> commit `77afd2c`: 84 / 9 / 67 / 20 FIREWALL / 0 ERROR, the first with the
> `FIREWALL` outcome, and the last with EBRAINS-RI), is in the git history at `403e185`.
> The previous published run, `web-36` ([run 42986689788](https://github.com/marioreale/eosc-basic-compliance/actions/runs/42986689788), 11 November,
> commit `7b215f2`: 83 / 7 / 90 / 0 as collected, 81 / 7 / 72 / 20 FIREWALL when
> rescored; the first with Latvia and Scholarly Commons, and EBRAINS-RI complete
> again after its time-out in `web-35`), is in the git history at `77afd2c`.
> The previous published run, `web-35` ([run 42040464373](https://github.com/marioreale/eosc-basic-compliance/actions/runs/42040464373), 5 November,
> commit `fc050b3`: sixteen nodes, 76 / 6 / 68 / 10, degraded: EBRAINS-RI timed
> out and GÉANT answered 403), is in the git history at `7b215f2`.
> The previous published run, `web-34` ([run 40486581247](https://github.com/marioreale/eosc-basic-compliance/actions/runs/40486581247), 27 October,
> commit `55657ac`: 85 / 7 / 68 / 0, GÉANT served for the first time since
> `web-22`, EBRAINS-RI complete), is in the git history at `76eeac0`.
> The run before it, `web-33` ([run 39489960802](https://github.com/marioreale/eosc-basic-compliance/actions/runs/39489960802), 20 October,
> commit `1353fda`: 81 / 7 / 72, the first with **EOSC Node Germany**), is in
> the git history at `55657ac`. Germany is unchanged in `web-35`, `web-36` and `web-37`: 3 PASS (1, 4
> and 7), 4 review and 3 FAIL (5b, 5c and 6) on its "Coming soon" page.
> One run between was not published: `web-32` ([run 39387128370](https://github.com/marioreale/eosc-basic-compliance/actions/runs/39387128370), 20 October,
> commit `dab73b4`, the first with the per-node time limit) stopped EBRAINS-RI at
> 300 s, after its landing page and seven linked pages, so its ten points were
> `ERROR`; the run went on and finished all fifteen nodes. In `web-33` EBRAINS-RI
> completed normally. Since 20 October 2026 each node is bounded as a whole
> (`--node-timeout`, default 300 s): a node that hangs is recorded as `ERROR`
> and the run moves on.
> The previous published run, `web-31` ([run 39321743220](https://github.com/marioreale/eosc-basic-compliance/actions/runs/39321743220), 19 October, commit
> `e9c5f9c`: fifteen nodes, 78 / 4 / 68, PaNOSC at its new address
> `https://panosc.eu/panosc-eosc-node`), is in the git history at `1bebc33`;
> before it, `web-29` was cancelled at the job's 30-minute limit while
> collecting EBRAINS-RI, and `web-30` was EBRAINS-RI alone.
> The previous run, `web-28` ([run 37943784224](https://github.com/marioreale/eosc-basic-compliance/actions/runs/37943784224), 9 October, commit `df4be09`), which added
> EBRAINS-RI and Life Sciences Connect, is in the git history at `61e4e36`; `web-27`
> ([run 37692836637](https://github.com/marioreale/eosc-basic-compliance/actions/runs/37692836637), 7 October) at `8b4ca7b`.
> Before `web-14`, `web-13-rescored` (the
> evidence of `web-13` scored offline against the re-issued v3.2) and `web-13`
> itself ([run 36494907672](https://github.com/marioreale/eosc-basic-compliance/actions/runs/36494907672)), scored under the
> discarded first copy of v3.2, were published. The hand review of the run of
> 24 September is kept as history in
> [results/REVIEW-2026-09-24.md](results/REVIEW-2026-09-24.md). Its findings
> still apply wherever a page has not changed, but it does not cover this run.
>
> **What v3.2 changed.** Only item 5. The purpose description, the Acceptable
> Use Policy and the User Access Policy of every Node Exchange resource must now
> be available **both** on the NLP that presents the resource, directly or via
> intermediate pages the NLP links to, **and** in the resource's EOSC Catalogue
> metadata; v3.1 asked for either. The v3.2 document was re-issued on
> 29 September 2026 with that wording. The first copy required the policies
> "directly on the NLP" and is discarded. So a pointer on a policies, legal,
> services or resources page linked from the landing page now counts, and the
> crawler follows such links to find one. A landing page with no pointer anywhere
> the tool can see **fails** 5b or 5c; if it links to such a page the tool did
> not read, the point is review. Since `web-14` this has settled two of the three
> nodes that failed 5b and 5c under the first copy: CERN now passes both, and
> Data Terra fails both after its services pages were read; PaNOSC is review.

All twenty configured nodes were fetched on 17 December 2026 at `--depth 2`
(143 page requests: 20 landing pages, 84 direct links, 39 second-hop pages; the
shared fetch budget reached 39 of 60) and
assessed against the official unscoped names list, now twenty names. None was skipped. Names that the automatic masking does not cover were removed by hand with same-length placeholders: CERN's quotation attribution (text and screenshot), EGI's coordinator (text and link address), a person quoted on a Czechia news page, about thirty staff, board and news-author names on BBMRI-ERIC's and EGI's pages, and on BBMRI-ERIC's `dev3.` pages (`web-25`) its Director General, its advisory board, its Stakeholder Forum chair, its head of public affairs and its finance and project staff, about 120 names on GÉANT's executive team, governance and membership pages in `web-16`, `web-22` and again in `web-34` (including names cut short in link labels; GÉANT's page was not served in `web-23` to `web-33`, `web-35` to `web-44` and `web-46` to `web-51`), two staff names in a news item on EUDAT's new page, an image credit on Data Terra's new page, the people named in the captions of historical public-domain photos on Poland's page (`web-27`), on EBRAINS-RI's pages (`web-28`) its CEO, a section head, its press contact, the authors of three testimonials and two people in news items and image captions, the coordinator named in a video title in Life Sciences Connect's screenshot (`web-28`), the author credited in the document log of BBMRI-ERIC's Acceptable Use Policy and a person interviewed in an EBRAINS-RI news item (`web-31`; the same in `web-33` and `web-34`, where Germany's page carries no personal data; in `web-35` also a professor named in an EBRAINS-RI news item and the surname of BBMRI-ERIC's head of public affairs, next to a masked contact line; in `web-36` and `web-37` the same names again, and the pages of Latvia and Scholarly Commons carry no personal data; in `web-38` the same names again where the pages still carry them, and the coordinator named on METROFOOD-RI's page, also next to her initials; in `web-39`, `web-40`, `web-42`, `web-43` and `web-44` the same names again, and Scholarly Commons' new cookie table names no person; Life Sciences Connect's new page has no video title, so its screenshot needs no mask; in `web-44` also six staff names on Life Sciences Connect's About page, now reached by a click, and the dataset author lists and one author named in a description on EOSC Poland's software search page, now read in full; in `web-45` the same names again, the board and delegate names on GÉANT's governance and membership pages, served again (including a name cut short in a link label), twenty more dataset author lists on EOSC Poland's software search page, a person honoured in a species description there and the authors of its species name, while Scholarly Commons' embedded frames, now read, name no person; in `web-47` the same names again where the pages still carry them, none of GÉANT's, as its page was not served, and EOSC Poland's software search page now lists only the nine CESSDA author lists already masked in `web-45`, not the twenty Gdańsk ones or the species description; one new name, the author of a news item on EGI's page, masked with an eight-character placeholder, `[remove]`, to keep the length), and the author lists of publication citations on Czechia's, EOSC DTO's and PaNOSC's pages. Masking changed no verdict, message or evidence line. `web-48` carries the `web-47` placeholders over (143 replacements); its new text names no one not already masked. `web-49` and `web-50` carry the placeholders over in the same way, with the same counts in every file; in `web-50` the credits on ENVRI's page, which name four people, were masked the same way. `web-51` carries them over in the same way (174 placeholders); EOSC Poland's software search page again lists the twenty Gdańsk author lists and the species description first masked in `web-45`, which take their `web-45` placeholders again, and Life Sciences Connect's coordinator is named once more, in a new quotation. Two pages were masked by hand for the first time: the team table on Switzerland's Consortium page (seven names: coordinator, operations, cybersecurity, legal, communications and dataspace roles; 14 replacements) and, on Latvia's pages, served for the first time, the WordPress author handle that carries a person's first name (8 replacements); the other author handle, an admin account, was left. Masking the handle changed one evidence line (Latvia, point 2, the opening text of its About page) and no verdict or message. In all, 196 placeholders in fourteen evidence files. CERN's attribution strip was copied from the published screenshot again; the new screenshots of Switzerland and Latvia and the other changed ones show no personal name.

The per-node results are **not reproduced here**. The full matrix, with the
evidence behind every verdict, is in the report linked above:
**[Latest results](results/results.md)**.

180 cells at depth 2: 🟢 86 PASS · 🔴 4 FAIL · 🟠 70 review · <img src="results/firewall-icon.png" alt="" height="16"> 20 Firewall · 0 ERROR. Scholarly Commons' former 5b and 5c FAILs were false negatives, corrected in `web-45` (below).

- **EBRAINS-RI** (removed on 16 November 2026; not in `web-38`; this entry is kept as history) completed again in `web-36` and `web-37`, with the same verdicts as in
  `web-34`; in `web-35` it was `ERROR` on all ten points, because its collection
  reached the per-node limit of 300 s after the landing page and seven linked
  pages, as in the unpublished `web-32`. First assessed in `web-28`, it had 5 PASS, 1 FAIL and 4 review at
  depth 2 (the editions of 9 October said 6 PASS and 3 review, which was wrong). Point 4 fails: none of the landing page's 126 links goes to
  `eosc.eu`, although the node's entry exists at
  `https://eosc.eu/building-the-eosc-federation/eosc-node-ebrains-ri/`. 5b and 5c
  pass as pointers: its "Terms & Policies" page links the General Terms of Use
  and the Access Policy (PDFs, not read). Point 6 passes at depth 2 only: its Contact
  page, reached at the second hop from the Media Contact page, uses ticketing
  wording; at depth 1 that page was beyond the link cap and the point is review.
  Point 3 is review: the page does not write an approved name ("EBRAINS RI" is
  there, without "EOSC Node"), and no EOSC image was found in the markup.
- **EOSC Node Germany**, first assessed in `web-33`, has 3 PASS, 3 FAIL and 4
  review. Its landing page, `https://eosc-node.de/`, says "Coming soon": it
  states scope, intended users and responsible organisation (NFDI), shows the
  "EOSC Node | Germany" logo and writes "EOSC Node Germany", links its own
  `eosc.eu` entry (point 4 passes) and is in English. Its only other links are
  NFDI's site, a "Details" page on `nfdi.de` and "Imprint and Data Privacy";
  none matched a checklist point, so no linked page was read at either depth.
  5b, 5c and 6 fail because no policy, contact or helpdesk link is on the page.
  These FAILs describe a placeholder page; a reviewer should check whether the
  imprint gives a contact route before quoting 6.
- **EOSC Node Latvia**, first assessed in `web-36`, was not served in `web-36`
  to `web-47`: `https://eosc.lv/en/` answered `HTTP 403` with Cloudflare's
  "Performing security verification" page (2 links, 5 DOM elements, no linked
  page read), so all ten points are <img src="results/firewall-icon.png" alt="" height="16"> `FIREWALL` (since `web-37`). Its eosc.eu entry exists
  (checked live on 10 November 2026); whether the page links it is unknown.
- **Scholarly Commons**, first assessed in `web-36`, had 4 PASS, 2 FAIL and 4
  review in `web-37` to `web-40`, 3 PASS, 2 FAIL and 5 review in `web-42` to
  `web-44`, and has 4 PASS and 6 review in `web-45` and `web-47`. Its page rendered in full:
  point 1 passes (served anonymously), point 4 passes (it links
  `https://eosc.eu/building-the-eosc-federation/eosc-node-scholarly-commons`)
  and point 7 passes. Point 6 passed up to `web-40` ("Contact the Node team",
  OpenAIRE's helpdesk); from `web-42` the link goes to the node's own `/contact`
  page, a form that names no helpdesk, so 6 is review. The page also has a Login
  button. Point 3 is review: an image labelled "EOSC Node Scholarly Commons" was
  found, but the approved name is not in the page text (in `web-36` the shell's
  text had it, written "EOSC Node · Scholarly Commons"). Each page shows its
  content in a same-site embedded frame; up to `web-44` the tool read only the
  outer page, so the "About", "Terms & Policies" and "Contact" pages looked
  like the landing page and 5b and 5c were false FAILs (see the correction at
  the top). **Corrected in `web-45`:** the tool reads the frames, 5b passes (the
  contact page links the "Acceptable Use Policy" at `/terms-and-policies`) and
  5c is review (the UAP is a section of the same page, reached only by in-page
  links). In `web-36` it rendered only a 169-character shell and was review on
  points 1 to 6.
- **GÉANT** was not served in `web-35` to `web-44`, nor in `web-46` and `web-47` (from `web-37` all ten points were <img src="results/firewall-icon.png" alt="" height="16"> `FIREWALL` whenever it was not served): `https://geant.org/geant-eosc-node/`
  answered `HTTP 403` and redirected to `?ki-cf-botcl=1`, Cloudflare's "Performing
  security verification" page (2 links, no linked page read). Up to `web-36`, before the
  `FIREWALL` outcome, only point 7 (English) passed and the other nine were
  review, because the challenge page is too small to conclude absence. **It was
  served again in `web-45`** (`HTTP 200`, redirected to
  `https://geant.org/projects/geant-eosc-node/`, 10197 characters), with the same
  verdicts as in `web-34`, its previous served run: 5 PASS and 5 review at both
  depths. Points 1, 4 (its own `eosc.eu` entry), 5b (the "GÉANT Node Acceptable
  Use Policy" page, read), 6 (its contact page) and 7 pass; 1R, 2, 3, 5a and 5c
  are review. **In `web-46` and `web-47` it was behind the challenge again**
  (`HTTP 403`, `?ki-cf-botcl=1`), so all ten points are <img src="results/firewall-icon.png" alt="" height="16"> `FIREWALL` in the
  published run. Whether a later run is served cannot be predicted. Its
  robots.txt answers `HTTP 403`, which the tool reads as nothing disallowed.
- **Life Sciences Connect** was `ERROR` on all ten points in `web-38` (its landing page timed out) and is back in `web-39` with its `web-37` verdicts, on a new page layout (six links captured). First assessed in `web-28`, it has 6 PASS and
  4 review in `web-44`, `web-45` and `web-47` (3 PASS, 3 FAIL and 4 review up to `web-43`). It links its own `eosc.eu` entry (point 4). Up to `web-43` the tool captured only
  the page's real links, because its HOME, ABOUT and CONTACT US menu items are
  `<a>` elements with no `href` that navigate by script. **Points 5b, 5c and 6
  were false FAILs up to `web-43`**, and pass from `web-44`: a hand check on 9 October 2026 found a Contact page at
  `/contact-information` with `help@eosc-lifesciences-connect.eu`, and on 21
  November 2026 the footer item "AUP and UAP" (also an `<a>` without `href`)
  opens `/aup-and-uap` with both policies. Until the 21 November fix the tool
  could not reach either page (see the correction at the top); from `web-44` it clicks the four items and reads all four pages. Point 3 is review: the logo reads "EOSC Node | Life Sciences
  Connect" but the page text never writes an approved name.

- **Item 5 under v3.2.** CERN links no policy from its landing page, but its
  "Policies" page links an Acceptable Use Policy and a User Access Policy, and
  its "Services" page links both for each service; the tool fetched both
  policies, so 5b and 5c pass. Data Terra, at its new address
  `https://www.earth-data.eu/` (in English), now links "EOSC Node Data Terra
  Acceptable Use Policy and User Access Policy" on its documentation site, so
  5b and 5c pass as pointers (another site, not fetched); up to `web-24` the
  label named the AUP only and 5c was review. At the old address, `www.data-terra.org/eosc/`, both failed.
  PaNOSC now links "Acceptable User Policy and User Access Policy" to a
  PaNOSC Node User Policies page, which was read, so 5c passes. 5b is review:
  the label says "Acceptable User Policy", which the vocabulary does not read as
  an Acceptable Use Policy; a reviewer should pass it, since the page is both.
  Slovakia links one document that covers both, and passes both. BBMRI-ERIC's
  `dev3.` page (`web-25`) links an "Acceptable Use Policy" PDF, so 5b passes as
  a pointer; 5c is review, because no User Access Policy is linked from it or
  the nine pages read, and v3.2 allows one document for both. Up to `web-23`,
  from its `www.` page, it passed both through its Access Policies page; in
  `web-24` the `dev3.` page was not fetched. EGI
  (its "EGI User Access Policy (UAP)", a PDF) passes both; a PDF is not read,
  so this is a pointer. Czechia passes 5b on its AUP (a PDF); 5c, which passed
  on a CESNET UAP up to `web-23`, has been review since `web-24`: no User
  Access Policy link was found. EOSC DTO passes both
  since `web-18`: its Catalogue page links "AUP and access policy". Italy
  passes both: it links "Infrastructure AUP/UAP" to D4Science's policy page and
  a Terms of Use page, which was read; a third link, "Review resource access
  conditions", returns 404, and the evidence reports it. EUDAT now links both an
  Acceptable Use Policy and a User Access Policy, both read, and passes both
  (5c was review up to `web-23`). EOSC Finland now links "User Access Policy and the
  Acceptable Use Policy" to its Node Policies page, which was read, and passes
  both (5c was review up to `web-24`). Poland passes both since `web-27`: its
  "Acceptable Use Policy" link goes to its Terms of use, and a new "User Access
  Policy" link goes to its privacy policy page, which a reviewer should confirm
  serves as the User Access Policy (up to `web-26` 5c was review). GÉANT, when its page is served (`web-22`, `web-34`, `web-45`; not in `web-47`), links a "GÉANT
  Node Acceptable Use Policy" page, which was read, so 5b passes; 5c is review,
  since no separate User Access Policy is linked and v3.2 allows one document
  for both. In `web-23` to `web-33`, in `web-35` to `web-44` and in `web-46` to `web-47` its page was not served; it was in `web-45`. A PASS covers
  only the
  NLP half: no node's Catalogue metadata was read.
- **CERN** was assessed at its new Node Landing Page, `https://eosc.cern/`, for
  the first time: 6 PASS and 4 review. Points 1 and 4 moved from review
  to `PASS`: the page is public, with real content, and links to its own
  `eosc.eu` entry. Points 6 (a Contact page with a helpdesk) and 7 pass as
  before. 5b and 5c pass through its Policies page (see above). Point 3 is review: the logo
  reads "EOSC Node | CERN", but the name is not in the page text. The previous
  URL was an INDIGO IAM sign-in form.
- **EOSC Node Poland**, first assessed in `web-10`, has 6 PASS and 4 review in
  `web-27`. The page is public (point 1), in English (point 7), links to its
  Acceptable Use Policy (5b), a User Access Policy (5c, since `web-27`) and
  `support@eosc.pl` (6), and its own entry
  `https://eosc.eu/building-the-eosc-federation/eosc-node-poland/` (point 4,
  which failed before `web-23` because its only `eosc.eu` link was the
  homepage). In `web-26` the page rendered only its header and footer, so point
  4 was review for that run; in `web-27` it rendered in full again. Point 3 is
  review: the page writes "EOSC Node Poland", which matches the approved list,
  but whether the logo is clearly shown is a judgement.

Compared with the reviewed run of 24 September 2026 (twelve nodes, 44 / 6 / 70),
the runs of 26 September found:

- **EOSC Node Italy** appears for the first time. It has 3 PASS, 2 FAIL and 5
  review. Point 4 fails because the page has no link to `eosc.eu`. Point 6 fails
  because none of its links is a contact route. The page did render, with 15
  links, but its main text is short (191 characters), so both FAILs deserve a
  human look before they are quoted.
- **Czechia** now links only to the federation index, not to its own `eosc.eu`
  entry, so point 4 moved from `PASS` to `FAIL`. Points 5b and 6 moved from
  review to `PASS`.
- **GÉANT** got a Cloudflare `HTTP 403` again, as on 21 September. Points 1, 4, 5b
  and 6 moved to review: the tool does not turn bot protection into a verdict.
- **BBMRI-ERIC** was collected again from its public `www.` page, with the same
  verdicts.

No other verdict changed.

**The most repeated finding has been checklist point 4.** Every node has a
dedicated page under `eosc.eu/building-the-eosc-federation/` — the slugs were
read from the live index. In `web-25`, for the first time, **every one of the
twelve landing pages read links to its own**; in `web-26` eleven did, because
Poland's page rendered almost empty, in `web-27`, `web-28`, `web-31`, `web-33` and `web-34` all twelve do again, in `web-35` eleven, because GÉANT's page was not served, and in `web-36` and `web-37` eleven again, for the same reason (from `web-38` to `web-47`, METROFOOD-RI, which linked EOSC Beyond but nothing on `eosc.eu`, was the one node read that failed it; in `web-48` it links its own dedicated page, so no node read fails it); of the two nodes added in `web-28`, Life Sciences Connect links its own and EBRAINS-RI links nothing on `eosc.eu`; Germany, added in `web-33`, links its own; of the two added in `web-36`, Scholarly Commons links its own since `web-37` (in `web-36` it rendered only a shell) and Latvia's page has not been served. EOSC Finland, the last to fail
(it linked to nothing on `eosc.eu`), now links
`https://eosc.eu/building-the-eosc-federation/eosc-node-finland`. PaNOSC (which
linked only the federation index, then only the User Forum) and Poland (which
linked only the `eosc.eu` homepage) fixed theirs on 2 October 2026.

BBMRI-ERIC (from its `www.` page up to `web-23`, and from its `dev3.` page in `web-25`), CERN, Czechia (since `web-16`), Data Terra (since `web-21`, at
`earth-data.eu`), EOSC DTO, EGI (since `web-15`), EUDAT, Italy (since `web-18`,
at `eosc.it`), PaNOSC and Poland (since `web-23`; Poland's page rendered almost empty in `web-26` only), EOSC Finland (since `web-25`) and Slovakia link correctly;
GÉANT does too whenever its page is served (`web-16`, `web-22`, `web-34`, `web-45`; not in `web-35` to `web-44` or in `web-47`). The failure
names the exact URL that is missing, so the fix is a one-line edit.

Point 4 is also the checklist's sharpest point: it names a specific page and
excludes two specific near-misses, so it can be decided mechanically. Most of the
rest cannot be.

### What each column means

| Column | The question it answers | Can a tool decide it? |
|---|---|---|
| [`1`](results/checklist-v3.2.html#p1) | Is the landing page served to an anonymous visitor, or behind an EOSC AAI login? | yes, by inspection |
| [`1R`](results/checklist-v3.2.html#p1R) | Are the Node Exchange resources the page links to also public or behind EOSC AAI? | no, human judgement |
| [`2`](results/checklist-v3.2.html#p2) | Does the page itself say what the node is and what it offers? | no, human judgement |
| [`3`](results/checklist-v3.2.html#p3) | Does the page use the official Tripartite-approved node name? | partly |
| [`4`](results/checklist-v3.2.html#p4) | Does the page link to this node's own page on eosc.eu? | yes, by inspection |
| [`5a`](results/checklist-v3.2.html#p5a) | Does each resource have an English purpose description, on the page and in the Catalogue? | no, human judgement |
| [`5b`](results/checklist-v3.2.html#p5b) | Is an Acceptable Use Policy linked from the page itself, and does it actually load? Since v3.2, no link is a FAIL | partly |
| [`5c`](results/checklist-v3.2.html#p5c) | Is a User Access Policy linked from the page itself, and does it actually load? Since v3.2, no link is a FAIL | partly |
| [`6`](results/checklist-v3.2.html#p6) | Can a user find a support or helpdesk route? | partly |
| [`7`](results/checklist-v3.2.html#p7) | Is the landing page itself in English? | yes, by inspection |

Full requirement text for every point, quoted from the source document, is in
**[checklist v3.2 explained](results/checklist-v3.2.html)** — generated from the same
`checklist/v3.2.yaml` the checks read, so the explanation cannot drift from the rules.

`1R` is not a numbered point in the source checklist. Point 1 covers two things: the
landing page must be public or behind EOSC AAI, and so must *"every Node Exchange
resource it links to, directly or via intermediate pages"*.
Those are different questions with different answers, so they are scored as separate
columns. `1R` is always *review*: it quantifies over every resource reachable from the
page, and whether a login is genuinely EOSC AAI compliant is settled under
requirement [P.2] of the Production 1.0 Checklist for EOSC Nodes, not by reading HTML. Splitting it out stops a node appearing to satisfy the
whole of point 1 when only the page itself was checked.

## Why so much "review"

Of the 10 points, **3 are decidable by inspection** (1, 4, 7), **4 only partly**
(3, 5b, 5c, 6), and **3 require a human reading the page** (1R, 2, 5a).

`review` is a deliberate verdict, not a gap. Point 2 asks whether the page
"clearly state[s]" scope, users and responsible organisation — "clearly" is a
judgement about a reader, and a tool that scored it would be inventing a
threshold the checklist does not set. Point 5 quantifies over "all Node Exchange
research resources offered by the Node", which a single page request cannot
enumerate, and since v3.2 it also requires the same information in each
resource's EOSC Catalogue metadata, which the tool does not read. So the tool
extracts the relevant evidence, attaches it, and says who must decide. The one
part of point 5 it does decide is new in v3.2: an AUP or UAP must be linked from
the landing page or from a page it links to, so a page with no such link, and no
policies or services page left unread, fails 5b or 5c.

The asymmetry drives this: a false PASS is never investigated again, and a false
FAIL against a named organisation is expensive to retract. Where the tool cannot
be sure, it says so.

### Absence is not concluded from a page that did not render

Two pages in this run were not fully captured: the D4Science page is dominated by
a cookie-consent overlay (530 characters of main text, 20 links), and the EUDAT
portal returned `HTTP 500` and yielded 61 characters and no links at all.
Reporting "no contact route exists" from either would say more about the tool, or
about a transient outage, than about the node. Both are downgraded to `review`
with the reason stated — which is exactly what happened to EUDAT here, rather
than its ten points turning into ten spurious failures. A well-rendered page with
a genuinely missing link still FAILs — the gate is not a blanket excuse
(`test_a_well_rendered_page_still_fails_when_the_link_is_genuinely_absent`).

## Verdicts

| | meaning |
|---|---|
| `PASS` | Satisfied, and the tool can show why. |
| `FAIL` | Violated, and the tool can show why. |
| `review` | A human must decide. Evidence is attached. |
| `ERROR` | The page could not be assessed at all. |
| <img src="results/firewall-icon.png" alt="" height="16"> `FIREWALL` | The site answered, but with a bot-protection challenge (Cloudflare's "Performing security verification" page) instead of the landing page. The node's server is up and responding, but nothing can be asserted about any point, so all ten are `FIREWALL`. Drawn as a solid red badge in the HTML report and as <img src="results/firewall-icon.png" alt="" height="16"> **Firewall** in Markdown, distinct from `FAIL` and `ERROR`. |

**When a result is `FIREWALL`.** Since 11 November 2026, when the landing page
answers `HTTP 403`, `429` or `503` with a challenge phrase ("Performing security
verification", "Just a moment…", "Attention Required", "verifies you are not a
bot") **and** a Cloudflare marker (the word Cloudflare, a "Ray ID", or a
`cf-`/`cf_` query parameter such as GÉANT's `?ki-cf-botcl=1`), every point of
that node is `FIREWALL`. These signals come from the same render as the
screenshot, so the verdict says what the screenshot shows. Before, those nodes
were `review` on points 1 to 6 and passed point 7 on the challenge page's own
English, a PASS that described Cloudflare, not the node; that PASS is gone. A
plain `403 Forbidden`, a served page that only mentions Cloudflare, or a fetch
error are not `FIREWALL` (`tests/test_firewall.py`). In runs `web-36` and
`web-37` this applies to **EOSC Node Latvia** and **GÉANT**; rescored with this rule, `web-36`
is 81 PASS, 7 FAIL, 72 review and 20 FIREWALL at depth 2 (79 / 7 / 74 / 20 at
depth 1), the same cells as before for the other sixteen nodes. Earlier runs in
the git history in which GÉANT was behind the challenge rescore the same way.

**When a cell is marked ✎.** Since 17 December 2026 a person who has read the
evidence can settle a cell the tool got wrong or cannot decide, by an entry in
[`reviews.yaml`](reviews.yaml) (node, points, `PASS` or `FAIL`, the landing page
URL it was made for, date, evidence, note; it names no person, as the
published results carry no personal data). The verdicts are still
never edited by hand: the determination is applied each time the results are
assessed, the tool's own verdict, message and evidence stay in the cell
(`automated_verdict` in `results.json`, `automated_verdict` and `reviewed_on`
in `results.csv`), and the HTML and Markdown reports mark the cell ✎, list it in
a banner above the matrix and show the maintainers' evidence in the node's
detail. A determination stops applying when the node's URL in `nodes.yaml`
changes, and the run says so. `--no-reviews` gives the tool's verdicts alone.
The first, for EOSC Node Latvia 5b and 5c, is described [above](#what-it-found).

## Usage

To install and run everything in one go, download
[`Linux-macOS-installer-runner.sh`](Linux-macOS-installer-runner.sh) from the top level of the
repository and run it from the folder that should contain the new clone (it
needs only `git` and `uv`):

```bash
curl -LsSfO https://raw.githubusercontent.com/marioreale/eosc-basic-compliance/main/Linux-macOS-installer-runner.sh
bash Linux-macOS-installer-runner.sh
```

It clones the repository into `./eosc-basic-compliance`, runs `uv sync --locked`,
the tests, `ruff` and `basic-check points`, installs Chromium, then runs
`basic-check run` against every node in `nodes.yaml`. It stops at the first step
that fails. Step by step, the same is:

```bash
uv sync
uv run playwright install chromium --with-deps

uv run basic-check points            # the checklist, and what is decidable
uv run basic-check collect           # landing page + <=1 level of links -> results/evidence/
uv run basic-check collect --depth 0 # landing pages only, one request per node
uv run basic-check collect --max-children 4   # tighter cap (default 8 per node)
uv run basic-check collect --only egi,geant   # a subset, for a gentle re-run
uv run basic-check run --skip Italy,Slovakia  # every node except these (ids or names)
uv run basic-check assess            # evidence -> results/{index.html,results.md,.csv,.json}
uv run basic-check run               # collect + assess
uv run basic-check run --depth 2     # follow one further hop (see below)
uv run basic-check show data-terra   # one node's results in the terminal
```

### Command-line options

`uv run basic-check --help` lists the commands, the node ids and some examples,
and `uv run basic-check <command> --help` lists that command's options. The
tables below give the same information. Only `collect` and `run` contact the
nodes; `assess`, `points` and `show` work offline.

| Command | What it does |
|---|---|
| `collect` | Fetches each landing page and saves the evidence, with personal data masked. The only step that sends requests to the nodes, together with `run`. |
| `assess` | Applies the checklist to the evidence already saved and writes `results.json`, `results.md`, `results.csv` and `index.html`. |
| `run` | `collect`, then `assess`, in one go. |
| `points` | Prints the ten checklist points and whether each can be decided by a script. |
| `show <node_id>` | Prints one node's results from an existing run. |

**Listing the configuration** (on `basic-check` itself, without a command; offline)

| Option | What it's for |
|---|---|
| `--list-nodes`, `--list-nodes-ids` | The node ids in `nodes.yaml`, one per line. The two names are the same option. |
| `--list-nlps` | Each node id with its Node Landing Page URL from `nodes.yaml`. |
| `--list-approved-names` | Each node id with its approved name, from `checklist/approved-names-scoped.txt`. |
| `--print-config` | A table with one row per node: id, Node Landing Page URL and approved name, with the files they come from. |
| `--update-nlp <node id> <URL>` | Changes that node's Node Landing Page URL in `nodes.yaml`: only its `url:` line, preceded by a dated comment with the old URL. The new URL must be absolute https and not another node's. Nothing is fetched or committed, and `results/` is not touched. |
| `--restore-default-config` | Puts `nodes.yaml` (the node list and every Node Landing Page URL) back as it was downloaded from GitHub, undoing `--update-nlp` and hand edits. The replaced file is kept as `nodes.yaml.<date-time>.bak`, and the output names every node whose URL was restored, added back or removed. The default is shipped inside the package, so this works without git. Nothing is fetched or committed, and `results/` is not touched. |
| `--show-node <id or name>` | One node's configuration: its id, Node Landing Page URL and approved name, as its `--print-config` row. An id or a name, in any case, as for `--skip`. |

**Which nodes to check** (`collect`, `assess`, `run`)

| Option | What it's for |
|---|---|
| `--nodes`, `-n <path>` | A node list to use instead of `nodes.yaml`: a separate list of candidate nodes, or the list an old run was collected with, to rebuild it. |
| `--only <ids>` | Fetch only these nodes, as comma-separated ids (`egi,eudat`). Ids only, not names. Writing to `results/`, the report still covers every node and marks which were fetched again; with `--results DIR` it covers only these. |
| `--skip <ids or names>` | Leave these nodes out entirely: not fetched, not assessed, not in the report, which says they were skipped. An id or a name (`eosc-it`, `Italy`, `EOSC Node Italy`), in any case; comma-separated or repeated. A value that matches no node, or more than one, is an error. |
| `--url <url>` | Check a page that is not in `nodes.yaml`. Repeatable. Writes to `results/one-off/`, so the published run is never overwritten. Cannot be combined with `--only` or `--skip`. With `--node`, the alternative landing page to check for that node. |
| `--node <id or name>` | Check one configured node at an alternative landing page given with `--url`: every point, with the node's own id, name, `eosc_page` and approved name, but the page fetched from `--url`. `nodes.yaml` is not changed. Writes to `results/one-off/` (or a `--results` folder other than `results/`), and the report says the URL is not the configured one. Cannot be combined with `--only` or `--skip`. |
| `--update-results-for-node <id or name>` | `run` and `assess` only. Re-check one node and update only its row in the stored results, keeping every other row as it is: `run` fetches that one page again, `assess` re-judges its saved evidence offline. Refuses if the checklist or approved-name options differ from the stored run's. See [Updating one node's row](#updating-one-nodes-row---update-results-for-node). |
| `--accept-error` | With `--update-results-for-node` on `run`: merge the row even if the page could not be fetched. Without it a failed fetch changes nothing. |
| `--eosc-page <url>` | With a single `--url`: the node's own `eosc.eu` page, so a point 4 failure names the exact missing link. With `--node` it replaces that node's configured `eosc_page`. |

**How much to fetch** (`collect`, `run`)

| Option | Default | What it's for |
|---|---|---|
| `--depth 0\|1\|2` | `1` | `0` fetches the landing page only. `1` also follows links that can settle a checklist point (policies, contact, about) and, for item 5, policies, legal, services and resources pages. `2` follows one more hop from those pages, and the report shows both depths side by side. |
| `--max-children <n>` | `8` | The most linked pages followed per node at depth 1. `collect` only; `run` always uses 8. |
| `--fetch-budget <n>` | `60` | Depth 2 only: a hard limit on second-hop requests for the whole run, shared across all nodes. |
| `--node-timeout <s>` | `300` | The most seconds one node may take, landing page and linked pages together. A node that hits it gets `ERROR` on every point and the run moves on; `0` = no limit. |
| `--delay <seconds>` | `2.0` | The pause between hosts, to go easy on the servers. |

**How to assess** (`assess`, `run`)

| Option | What it's for |
|---|---|
| `--checklist`, `-c <path>` | A rules file to use instead of `checklist/v3.2.yaml`, for example `checklist/v3.1.yaml` to rebuild a run made between 26 and 28 September 2026, or `checklist/v3.0.yaml` for one made before. The item 5 rule follows the file: v3.0 and v3.1 apply the older "on the page or in the Catalogue" rule. `points` takes it too. |
| `--approved-names <path>` | A list of approved node names for point 3, replacing `checklist/approved-names.txt`. `node-id: Name` ties a name to one node; a bare name counts for every node. |
| `--no-approved-names` | Use no name list at all; point 3's name requirement is then not assessed. |
| `--strict-separators` | Match the separators in approved names exactly. By default spaces, `\|`, `-`, `–`, `:`, `/` and `·` count as equivalent. |
| `--reviews <path>` | Maintainer determinations to apply on top of the tool's verdicts, instead of `reviews.yaml`. Each replaces the verdict of its cell, keeps the tool's verdict beside it (`automated_verdict`) and is marked ✎ in every report. See [Maintainer determinations](docs/GUIDE.md#maintainer-determinations). |
| `--no-reviews` | Apply no maintainer determinations: report the tool's verdicts alone. |
| `--run <label>` | A label for the run, recorded in the report, such as `web-11` or `live-2026-09-24-no-italy`. By default, the current Rome time (CET, or CEST in summer) as `YYYY-MM-DD-HHMM`. |

**Where results go**

| Option | Commands | What it's for |
|---|---|---|
| `--results <path>` | `collect`, `assess`, `run`, `show` | A folder to write to or read from instead of `results/`, for example `/tmp/trial` for a scratch run. |
| `--one-off` | `show` | Read the `--url` and `--node` results in `results/one-off/`. |

**Node ids.** Each node's id is the `id:` field in `nodes.yaml`, and
`basic-check --help` prints the current list:

| Id | Node | Id | Node |
|---|---|---|---|
| `bbmri-eric` | BBMRI-ERIC | `eudat` | EUDAT |
| `cern` | CERN | `egi` | EGI |
| `eosc-cz` | EOSC Node Czechia | `geant` | GÉANT |
| `eosc-dto` | EOSC DTO (D4Science) | `eosc-pl` | EOSC Node Poland |
| `data-terra` | Data Terra | `eosc-it` | EOSC Node Italy |
| `eosc-fi` | EOSC Finland | `eosc-sk` | EOSC Node Slovakia |
| `panosc` | PaNOSC | | |

**Examples**

```bash
# Check only EGI and EUDAT, in a scratch folder, leaving results/ untouched
uv run basic-check run --only egi,eudat --results /tmp/trial

# Every node except Italy; --skip takes an id or a name
uv run basic-check run --skip Italy --results /tmp/trial

# Leave out two nodes, and fetch the landing pages only
uv run basic-check run --skip eosc-it,bbmri-eric --depth 0 --results /tmp/trial

# Re-assess Czechia from the evidence already in /tmp/trial, offline
uv run basic-check assess --only eosc-cz --results /tmp/trial

# One node's results from the published run
uv run basic-check show geant

# What is configured: ids, landing page URLs and approved names, one row per node
uv run basic-check --print-config

# The same for one node
uv run basic-check --show-node bbmri-eric

# Change a node's landing page URL in nodes.yaml (a local edit; commit it yourself)
uv run basic-check --update-nlp bbmri-eric https://new.example.org/eosc-node/

# Undo it: nodes.yaml back as downloaded from GitHub (the old file is kept as a .bak)
uv run basic-check --restore-default-config

# Re-check one node and update only its row in the stored results (fetches one site);
# the other rows are kept as they are. Try it on a copy of results/ first.
cp -r results /tmp/copy
uv run basic-check run --update-results-for-node bbmri-eric --results /tmp/copy

# The same from the evidence already saved, offline
uv run basic-check assess --update-results-for-node bbmri-eric --results /tmp/copy

# BBMRI-ERIC at an alternative landing page, nodes.yaml unchanged
uv run basic-check run --node bbmri-eric --url https://alt.example.org/eosc-node-bbmri-eric/
```

### Listing the configuration

```bash
uv run basic-check --list-nodes             # node ids, one per line
uv run basic-check --list-nodes-ids         # the same, under a second name
uv run basic-check --list-nlps              # id and Node Landing Page URL
uv run basic-check --list-approved-names    # id and approved name
uv run basic-check --print-config           # all three in one table
uv run basic-check --show-node bbmri-eric   # one node's row of that table
```

`--print-config` prints:

```text
Node id     Node Landing Page URL                                   Approved name
----------  ------------------------------------------------------  ------------------------
bbmri-eric  https://www.bbmri-eric.eu/eosc-node-bbmri-eric/         EOSC Node | BBMRI-ERIC
cern        https://eosc.cern/                                      EOSC Node | CERN
…
eosc-sk     https://eosc.sk/                                        EOSC Node | Slovakia

13 node(s). Ids and URLs from nodes.yaml; approved names from checklist/approved-names-scoped.txt.
assess and run use checklist/approved-names.txt by default: the same names, unscoped, so each counts for every node.
```

`--show-node` takes one node, by id or by name in any case as `--skip` does
(`eosc-it`, `Italy`, `EOSC Node Italy`), and prints that node's row of the
table under the same header:

```text
Node id     Node Landing Page URL                            Approved name
----------  -----------------------------------------------  ----------------------
bbmri-eric  https://www.bbmri-eric.eu/eosc-node-bbmri-eric/  EOSC Node | BBMRI-ERIC
```

A value that matches no node, or more than one, is an error that lists the ids.
`--list-nodes-ids` is another name for `--list-nodes`, with the same output.

The approved name next to each id comes from
`checklist/approved-names-scoped.txt`, the copy of the official list that ties
each name to a node. `assess` and `run` use `checklist/approved-names.txt` by
default, the same names unscoped, so there each name counts for every node; the
table says so under the rows. A node with no name in the scoped file shows
`(none)`. The flags can be combined (`--list-nodes --list-nlps`), print plain
columns that are never wrapped, so they can be piped to `grep` or `cut`, and are
refused together with a command. They read local files only and contact no node.

### Adding a node

Three files change together, all at the repository root, all edited by hand:

| File | What to add |
|---|---|
| `nodes.yaml` | The entry: `id`, `name`, `url` (the landing page **as registered** in the EOSC EU Node Contributors Dashboard, "Website address", section 1.2 field 6) and `eosc_page` (the node's own entry on `eosc.eu`, copied from the [federation index](https://eosc.eu/building-the-eosc-federation/) — look the slug up, do not guess it). |
| `checklist/approved-names.txt` | The node's approved name, exactly as the Tripartite list writes it, `EOSC Node \| ` prefix included. |
| `checklist/approved-names-scoped.txt` | The same name, prefixed with the node id: `cern: EOSC Node \| CERN`. |

Then `uv run pytest -q` before running the checker: `tests/test_nodes.py` and
`tests/test_checklist.py` fail with the specific problem if the three files
disagree, in milliseconds and without touching the network. Then
`basic-check collect --only <new-id>` and `basic-check assess`.

Nothing else in the repository needs changing, and nothing is auto-discovered.
[docs/GUIDE.md](docs/GUIDE.md) section 3 covers each field, the failure modes,
and what does and does not carry over if you maintain a copy on another host
such as GitLab.

### Worked examples

Section 11 of [docs/GUIDE.md](docs/GUIDE.md) and of
[docs/TEST-SUITE.md](docs/TEST-SUITE.md), and section 8 of
[docs/ANALYSIS-WORKFLOW.md](docs/ANALYSIS-WORKFLOW.md), give every file and
command for the three changes that come up most:

1. **Adding a node** and publishing a run that includes it, contacting only the
   new node's site.
2. **Changing a node's URL.** Only the `url` line in `nodes.yaml` changes;
   `basic-check --update-nlp <node id> <URL>` makes that edit for you.
   Until that node is collected again, `assess` warns, and both reports carry an
   "Evidence from a different URL" banner.
   `basic-check run --update-results-for-node <node>` then re-checks that node
   alone and updates only its row in the results.
   `basic-check --restore-default-config` puts `nodes.yaml` back as it was
   downloaded, keeping the replaced file as a `.bak`.
3. **Moving to a new revision of the checklist.** There is no URL to change: the
   tool never downloads the checklist. Commit the new document, add a
   `checklist/vX.Y.yaml` for it, and change the one line `DEFAULT_CHECKLIST` in
   `src/basic_check/cli.py`.

### How deep to go: `--depth`

| `--depth` | What is fetched | Requests in the 21 Sep 2026 run |
|---|---|---|
| `0` | The landing page only. | 9 |
| `1` **(default)** | The landing page, plus links from it that could settle a checklist point — policy, contact, about pages, and, for item 5, policies, legal, services and resources pages. At most 8 per node, 2 per purpose. | 31 (9 + 22) |
| `2` | The above, plus one further hop from those pages: a policy *index* that links on to the actual policy, for instance. At most 2 per fetched page and 1 per point, and the whole run shares a single `--fetch-budget` (default 60 requests). | 45 (9 + 22 + 14) |

Depth 2 exists for the case where the answer is one click past where depth 1 stops. It is not the default, for two reasons. The first is other people's servers: every extra hop multiplies requests against production sites that did not ask to be tested, which is why the budget is a hard ceiling for the whole run rather than a per-node limit. The second is that, on this federation, it has not yet changed anything.

```bash
uv run basic-check run --depth 2                    # bounded by the default budget
uv run basic-check run --depth 2 --fetch-budget 20  # stricter ceiling
```

**A depth-2 run reports both depths.** The report renders two summary tables — *Results at depth 1* and *Results at depth 2* — followed by a *What the second hop changed* section listing every cell whose verdict differs, and a table of exactly which pages the second hop fetched and what each was followed for. Both tables are computed from the **same capture**: the shallow view is the deep evidence with the second-hop pages set aside, not a second run. So any difference between the two tables is the extra hop, not the page changing between runs.

On the 21 September 2026 run, the second hop made 14 extra requests and changed **no verdict at all** — all 90 cells landed exactly where depth 1 had them. An earlier depth-2 run the same day, with 18 second-hop requests, also changed nothing. That is a finding rather than a disappointment: the points still marked review turn on a judgement ("clearly state") or quantify over things no crawl enumerates ("all research resources offered by the Node"), and no amount of fetching settles either kind. The published run `web-13` of 28 September 2026 is the latest check: 19 second-hop pages, and again no verdict changed in 130 cells. Run it yourself before assuming the same holds for another federation or a later date.

### Checking a page that is not in `nodes.yaml`

`--url` runs the full checklist against any page without editing configuration.
Repeatable, and it writes to `results/one-off/` so a published run is never
overwritten:

```bash
uv run basic-check run --url https://example.org/our-eosc-node/
uv run basic-check run --url https://a.example/ --url https://b.example/
uv run basic-check show example-org-our-eosc-node --one-off
```

Point 4 needs to know which `eosc.eu` page the node ought to link to. Without it
the point is still checked — a link to the federation index still fails — but the
message cannot name the URL that is missing. Supply it for a single URL with:

```bash
uv run basic-check run --url https://panosc.eu/panosc-eosc-node \
  --eosc-page https://eosc.eu/building-the-eosc-federation/eosc-node-panosc/
```

Reports from a `--url` run are titled **"Ad hoc page check (not a federation
run)"** and carry a marker at the top. They are otherwise identical in layout to
the real report, and a stray single-node file that looked official would be a
liability while a production decision is pending. `results/one-off/` is
git-ignored for the same reason.

`--url` cannot be combined with `--only`: `--only` filters ids in the nodes file,
and an ad hoc URL has no id there.

### Updating one node's row: `--update-results-for-node`

`--update-results-for-node NODE`, on `run` and `assess`, updates one node's row
in stored results and keeps every other row. The stored `results.json` is the
memory: its rows are copied as they are, the named node alone is checked again,
its row is replaced in place (or inserted in `nodes.yaml` order, if the stored
run skipped it), and `results.md`, `index.html` and `results.csv` are rebuilt.
With `run`, the node's page is fetched again into a scratch directory, and its
evidence and screenshot in the results directory are replaced only if the page
loaded; `--accept-error` records a failed fetch anyway. With `assess`, the
evidence already in `results/evidence/` is judged again, offline. It refuses
when there are no stored results, when the checklist or the approved-name
options differ from the ones the stored results record (a row judged by other
rules would not be comparable with the rest), and together with `--only`,
`--skip`, `--url`, `--node`, `--eosc-page` or `--run`. `results.json` keeps
the original `run_id` and time, gains `updated_at`, and lists every update under
`row_updates` with the node's previous URL, capture time and verdicts. Both
reports carry an **Updated rows** banner. The default directory is `results/`,
the published run, so pass `--results /tmp/copy` on a copy first.

```bash
cp -r results /tmp/copy
uv run basic-check run --update-results-for-node bbmri-eric --results /tmp/copy
uv run basic-check show bbmri-eric --results /tmp/copy
```

### Checking a node at an alternative URL: `--node`

To run every test against one configured node, but at a landing page other than
the one in `nodes.yaml`, name the node with `--node` and the page with `--url`:

```bash
uv run basic-check run --node bbmri-eric --url https://alt.example.org/eosc-node-bbmri-eric/
uv run basic-check show bbmri-eric --one-off
```

Unlike a bare `--url`, the node keeps its own id, name and `eosc_page`, so its
scoped approved name applies to point 3 and point 4 looks for its own `eosc.eu`
page. Only the page fetched changes; `nodes.yaml` is not touched. `--node`
takes an id or a name in any case (`bbmri-eric`, `BBMRI-ERIC`), needs exactly
one `--url`, and cannot be combined with `--only` or `--skip`. Add
`--eosc-page` to replace the node's `eosc.eu` page as well.

Results go to `results/one-off/`, or to another folder named with `--results`;
`--results results/` is refused, because the evidence file is named after the
node and would replace the reviewed evidence. The reports are titled
**"Alternative URL check (not a federation run)"**, carry an **Alternative URL,
not a federation run** banner naming both addresses, and `results.json` lists
the pair under `alternative_url`.

`--only` narrows which sites are contacted, not what the report covers: a subset
run still writes a row for every configured node, reusing evidence on disk for the ones it did not
re-fetch, and labels itself **Mixed freshness** so the reused rows are not taken
for fresh ones. Pass an explicit `--results DIR` when a genuinely narrower report
is what you want.

`--skip` is the opposite: it leaves the named nodes out of the run entirely.
They are not fetched, not assessed and not in the report. It takes ids or names,
case-insensitively (`--skip Italy,Slovakia` or `--skip Italy --skip Slovakia`).
A skipped node does not count as missing evidence, so `assess` does not exit 2
for it. The report is shorter, so it says so: a **Skipped by request** banner,
and a `skipped` list in `results.json`. A value that matches no node is an
error rather than being ignored. See [the guide](docs/GUIDE.md) section 4.

`collect` and `assess` are separate on purpose: assessment is re-runnable offline
against saved evidence, so changing a check never means re-requesting the pages.
`assess` exits non-zero if any configured node has no evidence, so a short table
cannot quietly look complete.

Edit `nodes.yaml` to change the list of nodes.

The official Tripartite-approved node names, used by point 3, are committed at
[`checklist/approved-names.txt`](checklist/approved-names.txt) and are used
automatically — no flag needed. To check against a different list, or none:

```bash
uv run basic-check assess                                  # official list (default)
uv run basic-check assess --approved-names my-names.txt    # your list instead
uv run basic-check assess --no-approved-names              # no list at all
```

Every report states which list the run used, together with its SHA-256, so a
stale list is detectable without re-running. Prefix a name with a node id
(`bbmri-eric: EOSC Node - BBMRI-ERIC`) to tie it to one node; the official list
is unscoped, so a match shows the name is on the page but not that it is that
page's own name, and the report says so. A scoped variant is committed at
[`checklist/approved-names-scoped.txt`](checklist/approved-names-scoped.txt) for
when you want that stronger claim — it finds the same five nodes, which is
evidence the headline is not an artefact of names leaking between pages. Word
separators are matched flexibly by default; `--strict-separators` requires the
exact glyphs and the report states which rule was in force.

In the published run of 26 September 2026, the official list matches **4 of
the 13** nodes assessed (5 of 12 on 24 September, when GÉANT's page was served;
2 of 9 on 21 September). That is a finding to review, not a verdict — point 3 stays
`MANUAL_REVIEW` either way. See
[the guide](docs/GUIDE.md#the-approved-names-file----approved-names) for the
format, how matching works, and what each node shows.

## Scope and limits

- **A short, bounded walk, not a crawl.** One level by default; `--depth 2` adds a
  single further hop under a run-wide budget, and the tool never follows a link it
  cannot use. Point 1R still cannot be settled either way: it quantifies
  over *every* resource reachable from the page, which no bounded depth covers.
  What one level does buy is that a policy link is checked rather than believed —
  a link labelled "Acceptable Use Policy" that 404s now **fails** point 5b instead
  of passing on the strength of its own label (unless the page also links the
  policy elsewhere: then the broken link is reported, and the point is judged
  on the others).
- **A block is not a finding.** A node that returns HTTP 403 to this tool is
  reported as *review*, never as a failure.  Turning that
  into "not publicly accessible" would be the checker blaming a node for its own
  request volume. Only 404/410 — a registered URL that does not resolve — fails
  point 1.
- **Logos** are detected from image markup. A logo delivered as a CSS background
  or an SVG sprite will be missed, so absence of logo markup is reported as *not
  proof of absence*.
- **AAI** compliance is verified under requirement [P.2] of the Production 1.0
  Checklist for EOSC Nodes (v1.4), not by reading a page. The
  tool only reports whether a login affordance is visible.
- **AUP and UAP are recognised separately** (5b, 5c), but since v3.2 the
  checklist allows one document to serve as both. A page that links only one of
  them passes that point and gets *review*, not FAIL, on the other; a document
  labelled as both (Slovakia's "Terms of Use (incl. AUP and UAP)") passes both.
  A licence link also earns review rather than FAIL, because v3.2 lets datasets,
  archives and software provide their AUP/UAP through a product licence.
- The registered NLP is whatever is in the EOSC EU Node Contributors Dashboard
  (§1.2, field 6). `nodes.yaml` is a local copy and can drift from it.

## Tests

```bash
uv run pytest -q          # 506 tests (2 opt-in browser tests skipped), no network
uv run ruff check src tests
```

Full instructions, including what needs a browser and what does not, are in the
**[installation, configuration and run guide](docs/GUIDE.md)**.

The tests are hermetic — they construct page evidence directly, so the suite
never touches a node's website.

Five tests exist because of mistakes this tool actually made, and are worth
reading as documentation of them:

| Test | The mistake it prevents |
|---|---|
| `test_a_well_rendered_page_still_fails_when_the_link_is_genuinely_absent` | Reporting "no contact route of any kind was found" from a page that had not rendered. That describes the tool, not the node. Absence-based failures are now gated on the page having actually rendered — and this test stops that gate becoming a blanket excuse. |
| `test_point1_does_not_fail_on_403_with_no_login_offered` | Asserted `FAIL` originally. Inverted after GÉANT returned 403 purely in response to this tool's own request volume. |
| `test_run_does_not_pass_typer_descriptors_to_its_helpers` | `basic-check run` was documented here as working and crashed on every invocation: calling a Typer-decorated function from Python passes its option *descriptors*, not their values. Nothing tested the CLI, so the suite was green throughout. |
| `test_url_runs_are_written_somewhere_else_by_default` | A one-off `--url` check writing into `results/` would replace the committed federation report with a one-row table, since `assess` rewrites those files wholesale. |
| `test_every_link_a_check_can_use_is_a_link_the_crawler_will_follow` | The crawler looked for "acceptable use" while the check also accepted "terms of use", so links the checks relied on were never fetched. Four PASSes were weaker than they appeared. Nothing failed; the output was just quietly thinner than it claimed. |

Two of them exist because probing found real bugs in this code:

- `test_point4_rejects_domains_that_merely_end_in_eosc_eu` — the first version
  used `netloc.endswith("eosc.eu")`, so `myeosc.eu` and `not-eosc.eu` satisfied a
  requirement about `eosc.eu`.
- `test_consent_overlay_blocks_an_absence_based_fail` — the first version reported
  "no contact route of any kind was found" for a page where it had actually only
  captured a cookie banner.

## Source

Checklist: *Node Landing Page Verification Checklist v3.2*, 28 September 2026 (earlier: v3.1 of 24 September and v3.0 of 15 September 2026, both kept in `checklist/`).
EOSC Federation node index: <https://eosc.eu/building-the-eosc-federation/>
