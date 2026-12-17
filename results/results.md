<p><a href="https://eosc.eu/building-the-eosc-federation"><img src="eosc-federation-logo.png" alt="EOSC Federation" height="48"></a></p>

# EOSC Node Landing Page compliance — checklist v3.2

Run `web-51` · 17 December 2026, 19:26 CET · 20 nodes · one page request per node plus 84 followed link(s), then 39 second-hop page(s) (depth 2).

> **This is not a compliance statement.** Points marked 🟠 review are ones this tool refuses to guess at: they either turn on a judgement ("clearly state") or quantify over things this tool does not enumerate ("all Node Exchange research resources").

**Node names.** 20 approved node name(s) were used, from the official list committed with the checklist (`checklist/approved-names.txt`, sha256 `8e6e0cdcec52…`), as an unscoped list: a match shows the name appears on the page but not that it is that node's own name. Separator glyphs are treated as interchangeable, so a page writing “EOSC Node - X” satisfies a list writing “EOSC Node | X”.

> **Reviewer determinations.** 2 cells carry a reviewer determination from reviews.yaml instead of the tool's verdict, marked ✎: EOSC Node Latvia 5b (FAIL → PASS, 2026-12-17); EOSC Node Latvia 5c (FAIL → PASS, 2026-12-17). The tool's own verdict, message and evidence are kept in each cell's detail.

🟢 PASS — satisfied, with evidence · 🔴 **FAIL** — violated, with evidence · 🟠 review — a human must decide · 🟣 ERROR — could not be assessed · <img src="firewall-icon.png" alt="" height="16"> **Firewall** — the site is up but served a bot-protection challenge (Cloudflare), so nothing can be asserted · ✎ reviewer determination (the tool's own verdict is in the detail)

This run was collected at `--depth=2`, so it is reported twice: once using only the landing page and its direct links, and once using the second hop as well. Both tables come from the **same capture** — the shallow view is the deep evidence with the second-hop pages set aside, not a separate run — so any difference between them is the hop itself and not the passage of time.

### Results at depth 1

Landing page plus links that can settle a checklist point (policies, contact, about). This is the default the tool ships with.

200 cells: 🟢 103 PASS · 🔴 4 FAIL · 🟠 83 review · <img src="firewall-icon.png" alt="" height="16"> 10 firewall.

| Node | 1 | 1R | 2 | 3 | 4 | 5a | 5b | 5c | 6 | 7 |
|---|---|---|---|---|---|---|---|---|---|---|
| BBMRI-ERIC | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| CERN | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| EOSC Node Czechia | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS |
| EOSC DTO (D4Science) | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| Data Terra | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| EOSC Finland | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| PaNOSC | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| EUDAT | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| EGI | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| GÉANT | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** |
| EOSC Node Poland | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟠 review | 🟢 PASS |
| EOSC Node Italy | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| EOSC Node Slovakia | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| Life Sciences Connect | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| EOSC Node Germany | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🔴 **FAIL** | 🔴 **FAIL** | 🔴 **FAIL** | 🟢 PASS |
| EOSC Node Latvia | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS ✎ | 🟢 PASS ✎ | 🟢 PASS | 🟢 PASS |
| Scholarly Commons | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS |
| METROFOOD-RI | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| ENVRI | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| EOSC Node Switzerland | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🔴 **FAIL** | 🟠 review | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS |

### Results at depth 2

The same evidence plus 39 page(s) reached one further hop out, under a shared run budget.

200 cells: 🟢 104 PASS · 🔴 4 FAIL · 🟠 82 review · <img src="firewall-icon.png" alt="" height="16"> 10 firewall.

| Node | 1 | 1R | 2 | 3 | 4 | 5a | 5b | 5c | 6 | 7 |
|---|---|---|---|---|---|---|---|---|---|---|
| BBMRI-ERIC | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| CERN | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| EOSC Node Czechia | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS |
| EOSC DTO (D4Science) | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| Data Terra | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| EOSC Finland | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| PaNOSC | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| EUDAT | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| EGI | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| GÉANT | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** | <img src="firewall-icon.png" alt="" height="16"> **Firewall** |
| EOSC Node Poland | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| EOSC Node Italy | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| EOSC Node Slovakia | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| Life Sciences Connect | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| EOSC Node Germany | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🔴 **FAIL** | 🔴 **FAIL** | 🔴 **FAIL** | 🟢 PASS |
| EOSC Node Latvia | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS ✎ | 🟢 PASS ✎ | 🟢 PASS | 🟢 PASS |
| Scholarly Commons | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS |
| METROFOOD-RI | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| ENVRI | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS | 🟠 review | 🟢 PASS | 🟢 PASS | 🟢 PASS | 🟢 PASS |
| EOSC Node Switzerland | 🟢 PASS | 🟠 review | 🟠 review | 🟠 review | 🔴 **FAIL** | 🟠 review | 🟠 review | 🟠 review | 🟠 review | 🟢 PASS |

### What the second hop changed

1 cell(s) differ. The depth-2 verdict is the one carried in the detail section below.

| Node | Point | At depth 1 | At depth 2 |
|---|---|---|---|
| EOSC Node Poland | 6 | 🟠 review | 🟢 PASS |

#### Pages the second hop fetched

| Node | Point it was followed for | Page | Served |
|---|---|---|---|
| BBMRI-ERIC | 6 | <https://dev3.bbmri-eric.eu/nl/helpdesk/> | 200 |
| BBMRI-ERIC | 6 | <https://www.bbmri-eric.eu/bbmri-helpdesk/> | 200 |
| BBMRI-ERIC | 2 | <https://www.bbmri-eric.eu/about/> | 200 |
| BBMRI-ERIC | 2 | <https://www.bbmri-eric.eu/about-us/bbmri-eric-governance-structure/> | 200 |
| BBMRI-ERIC | 5b | <https://www.bbmri-eric.eu/acceptable-use-policy-of-bbmri-eric-services/> | 200 |
| CERN | 2 | <https://eosc.cern/about/collaboration> | 200 |
| CERN | 5b | <https://eosc.cern/policies/aup> | 200 |
| CERN | 5c | <https://eosc.cern/policies/uap> | 200 |
| CERN | 2 | <https://eosc.cern/about/technology> | 200 |
| EOSC Node Czechia | 2 | <https://www.eosc.cz/en/about-eosc-cz/eosc-cz-in-data> | 200 |
| EOSC Node Czechia | 2 | <https://www.eosc.cz/en/about-eosc-cz/secretariat-eosc-cz> | 200 |
| EOSC Node Czechia | 2 | <https://www.eosc.cz/en/about-eosc-cz/templates-eosc-cz> | 200 |
| EOSC Node Czechia | 2 | <https://www.eosc.cz/en/about-eosc-cz/acknowledgement-and-citation> | 200 |
| EOSC Node Czechia | 6 | <https://dmp.eosc.cz/en/> | 200 |
| EOSC Node Czechia | 2 | <https://www.eosc.cz/en/about-eosc-cz/faq> | 200 |
| EOSC DTO (D4Science) | 5b | <https://www.d4science.org/policies/terms-of-use> | 200 |
| EOSC DTO (D4Science) | 6 | <https://www.d4science.org/support> | 200 |
| EOSC DTO (D4Science) | 5b | <https://www.d4science.org/terms-of-use> | 404 |
| EOSC DTO (D4Science) | 6 | <https://support.d4science.org/projects/eosc-node-eu-dto-support/issues/new> | 200 |
| Data Terra | 2 | <https://www.earth-data.eu/fr/about-2/> | 200 |
| EOSC Finland | 2 | <https://research.csc.fi/eosc-the-finnish-candidate-node/about/eosc-node-finland/eosc-aai-technical-guidelines/> | 200 |
| EOSC Finland | 6 | <https://research.csc.fi/training/csc-research-support-coffee-every-wednesday-at-1400-finnish-time/> | 200 |
| EOSC Finland | 2 | <https://research.csc.fi/eosc-the-finnish-candidate-node/about/eosc-node-finland/node-privacy-notice/> | 200 |
| EOSC Finland | 2 | <https://research.csc.fi/eosc-the-finnish-candidate-node/about/eosc-node-finland/service-description/> | 200 |
| EOSC Finland | 2 | <https://research.csc.fi/eosc-the-finnish-candidate-node/about/for-organisations/> | 200 |
| PaNOSC | 2 | <https://www.panosc.eu/about-panosc/photon-and-neutron-competence-centre/> | 200 |
| PaNOSC | 2 | <https://www.panosc.eu/services/pan-software-catalogue/> | 200 |
| EUDAT | 5b | <https://eudat.eu/eudat-cdi-aup/data-protection-and-privacy-policies> | 200 |
| EUDAT | 6 | <https://www.eudat.eu/catalogue> | 200 |
| EUDAT | 6 | <https://www.eudat.eu/contact-support-request> | 200 |
| EUDAT | 2 | <https://www.eudat.eu/about> | 200 |
| EUDAT | 5b | <https://b2access.eudat.eu/unitygw/VAADIN/files/terms-of-use.html> | 404 |
| EUDAT | 6 | <https://www.eudat.eu/contact-support-request?service=B2ACCESS> | 200 |
| EUDAT | 5b | <https://www.eudat.eu/b2access.eudat.eu/unitygw/VAADIN/files/terms-of-use.html> | 200 |
| EUDAT | 6 | <https://www.eudat.eu/contact-support-request?service=B2DROP> | 200 |
| EGI | 2 | <https://www.egi.eu/egi-federation/> | 200 |
| EOSC Node Poland | 6 | <https://eosc.pl/search/software?q=*&standard=true&exact=false&radioValueAuthor=A&radioValueExact=A&radioValueTitle=A&radioValueKeyword=A> | 200 |
| EOSC Node Switzerland | 2 | <https://eosc.ch/about/consortium/> | 200 |
| EOSC Node Switzerland | 2 | <https://eosc.ch/about/eosc-ch-charter/> | 200 |


## What each column means

Full requirement text and the reasoning behind each verdict: [checklist v3.2 explained](checklist-v3.2.html).

| Column | Question it answers | Can a tool decide it? |
|---|---|---|
| **1** | Is the landing page itself reachable without logging in (or via EOSC AAI)? | yes, by inspection |
| **1R** | Are the resources the landing page points to also public or behind EOSC AAI? | no, human judgement |
| **2** | Does the page state the node's scope, its intended users, and who runs it? | no, human judgement |
| **3** | Is the EOSC logo shown, together with the official Tripartite-approved node name? | partly |
| **4** | Does the page link to this node's own entry on eosc.eu (not the homepage or the index)? | yes, by inspection |
| **5a** | Is there an English purpose description for each research resource, on the NLP (or a page it links to) and in the EOSC Catalogue? | no, human judgement |
| **5b** | Is an Acceptable Use Policy (AUP) linked from the landing page or a page it links to (and in the Catalogue)? | partly |
| **5c** | Is a User Access Policy (UAP) linked from the landing page or a page it links to (and in the Catalogue)? | partly |
| **6** | Is there a way to contact the node's helpdesk? | partly |
| **7** | Is the landing page in English? | yes, by inspection |

## Points in full

**1 — NLP is publicly accessible, or reachable via EOSC AAI login** (decidable by inspection)  
The NLP [...] must be either publicly accessible without login, or accessible via login through the EOSC AAI. "Accessible via login through the EOSC AAI" means the page presents a login button or link pointing to the Node's EOSC AAI-compliant access mechanism, integrated and verified under requirement [P.2] of the Production 1.0 Checklist for EOSC Nodes, v1.4.

> Anonymous reachability is directly observable: fetch the URL without credentials and see whether the content is served. Branch (b) only matters when (a) fails.

**1R — Node Exchange resources linked from the NLP are public or behind EOSC AAI** (needs a human)  
[The NLP, and] every Node Exchange resource it links to, directly or via intermediate pages, must be either publicly accessible without login, or accessible via login through the EOSC AAI.

> Not decidable by inspection, and one level of link following does not close the gap. The requirement quantifies over every resource reachable from the page "directly or via intermediate pages", which is unbounded; this tool follows at most one level, and only links that can settle a specific point. Even with full traversal it would still require confirming that each login encountered is genuinely EOSC AAI rather than a local or institutional IdP, and whether a given login is EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist, not by reading HTML. Nor can a script tell which linked resources are Node Exchange resources. The tool reports how many followed pages were served anonymously and lists the outbound resource links it found, so a reviewer has a work list.

**2 — Scope, intended users and responsible organisation are stated** (needs a human)  
Clearly state the Node's scope, intended users and responsible organisation. (It is up to the Node to feature all the organisations involved).

> "Clearly state" is a judgement about whether prose communicates three things to a researcher. A keyword match would produce confident nonsense in both directions. The tool extracts the candidate passages and names the reviewer must read.

**3 — EOSC logo and official Tripartite-approved node name are visible** (partly decidable)  
Clearly and visibly show the EOSC logo and the official Tripartite-approved name of the Node.

> Presence of an EOSC logo image is checkable, with caveats: a logo rendered as a CSS background or inlined SVG sprite can be missed, and "clearly and visibly" is a judgement. The Tripartite-approved name is NOT checkable without the authoritative list of approved node names, which the tool does not have; supply it via --approved-names to turn this into a real check.

**4 — Link to the node's own dedicated page on eosc.eu** (decidable by inspection)  
Include a link to the Node's own dedicated page on the eosc.eu website — the Node's entry under eosc.eu/building-the-eosc-federation, not the eosc.eu homepage or the index page itself.

> Fully decidable and the sharpest point in the checklist: an href under eosc.eu/building-the-eosc-federation/ with a path segment beyond the index. The checklist explicitly excludes both the homepage and the index, so those are matched and rejected rather than ignored.

**5a — Purpose description in English, on the NLP (or a page it links to) and in the Catalogue, for each Node Exchange resource** (needs a human)  
For all Node Exchange research resources offered by the Node to EOSC users, a purpose description must be accessible in English both on the NLP presenting the resource to the users (directly on the NLP itself or via intermediate web pages linked by the NLP) and via the link to the resource's entry in the EOSC Catalogue [...], i.e. in the Metadata about the Resource in the Service or Research Products Metadata catalogues.

> Requires enumerating "all Node Exchange research resources offered by the Node", which is not derivable from the landing page alone, and reading each description; the Catalogue metadata half is not read by this tool at all. The tool reports the page's size and link count so a reviewer has a starting point.

**5b — Acceptable Use Policy (AUP) on the NLP or a page it links to, and in the Catalogue, for each Node Exchange resource** (partly decidable)  
For all Node Exchange research resources offered by the Node to EOSC users, the Acceptable Use Policy (AUP) must be accessible in English both on the NLP presenting the resource to the users (directly on the NLP itself or via intermediate web pages linked by the NLP) and via the link to the resource's entry in the EOSC Catalogue [...]. AUP/UAP can be provided via specific product licenses in the case of datasets, archives, software, i.e. non-Services resources. AUP and UAP can be provided through the same, single document. AUP and UAP do not necessarily need to be unique per service.

> The NLP half is checkable: a pointer to an AUP on the landing page or on a linked page the tool read (a policies, legal, services or resources page, followed for that purpose), and whether the target is served and reads like a policy. Since v3.2 its absence is a FAIL, because being in the Catalogue alone no longer suffices -- except when the NLP links to a User Access Policy (possibly one document for both) or to a licence (allowed for non-service resources), when the DOM did not arrive, or when the landing page links to a policies or services page the tool did not read; those are MANUAL_REVIEW. A policy named in the text without a link is recorded but does not count. Pages on other sites are not followed. A PASS covers the NLP half only: that the policy covers every resource presented, and that it is also in each resource's Catalogue metadata, remain a reviewer's check.

**5c — User Access Policy (UAP) on the NLP or a page it links to, and in the Catalogue, for each Node Exchange resource** (partly decidable)  
For all Node Exchange research resources offered by the Node to EOSC users, the User Access Policy (UAP) must be accessible in English both on the NLP presenting the resource to the users (directly on the NLP itself or via intermediate web pages linked by the NLP) and via the link to the resource's entry in the EOSC Catalogue [...]. AUP/UAP can be provided via specific product licenses in the case of datasets, archives, software, i.e. non-Services resources. AUP and UAP can be provided through the same, single document. AUP and UAP do not necessarily need to be unique per service.

> Same rule as 5b, with the roles swapped: a link to an Acceptable Use Policy turns a missing UAP into MANUAL_REVIEW, because the checklist allows one document for both. The two are still recognised separately -- an "Access Policy" is matched for 5c, an "Acceptable Use Policy" or "Terms of use" for 5b -- so a page that links only one of them gets a PASS on that point and a review on the other, not two PASSes.

**6 — Means of contacting the node helpdesk** (partly decidable)  
Provide means of contacting the Node helpdesk.

> A contact route (mailto:, contact/support/helpdesk page, contact form) is checkable. Whether it reaches a *helpdesk* rather than a generic press or info address is a judgement, so a generic-looking contact is flagged rather than passed silently.

**7 — The NLP itself is in English** (decidable by inspection)  
The NLP itself is in English. Other pages need not be, except for the information required by item 5.

> Statistical language detection over the page's main text, cross-checked against the declared lang attribute. Both are reported, because a mismatch between what a page declares and what it actually contains is itself worth seeing. The exception for item 5 information is assessed under 5a-5c, whose requirements already demand English.

## Detail

### BBMRI-ERIC
<https://dev3.bbmri-eric.eu/eosc-node-bbmri-eric/>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 10621 characters of text rendered
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 11 distinct external host(s) linked from the landing page
  - bsky.app (Bluesky)
  - directory.bbmri-eric.eu (Directory)
  - lifesciences.shorthandstories.com (Impact stories)
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - opening main text: "Home EOSC Node – BBMRI-ERIC EOSC Node – BBMRI-ERIC BBMRI-ERIC is one of the 13 candidate Nodes of the EOSC Federation. See the dedicated page on the EOSC website . Forming the European Open Science Cloud (EOSC), it champions research data management and application to guarantee scientists’ access to data-driven science. The European Open Science Cloud (EOSC) stands at the intersection of Europe’s ..."
  - organisation-like names found: CSC; ERIC; European Research Infrastructure Consortium
  - about page one level down: https://dev3.bbmri-eric.eu/about/ (HTTP 200) opening text: "Home About BBMRI-ERIC About BBMRI-ERIC BBMRI-ERIC is the European research infrastructure (RI) for biobanking and biomolecular resources, one of the largest RIs in the health and life sciences. Set up in 2013, BBMRI-ERIC now comprises 28 Member and Observer Co..."
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the name found is this node's own — an approved name was found in the page body, but the list supplied is unscoped, so it does not say which node the name belongs to.
  - EOSC-referencing image asset(s): 1
  - img: eosc-banner2-1-scaled.png
  - approved name matched from the unscoped list: "EOSC Node | BBMRI-ERIC" (the page writes it "EOSC Node – BBMRI-ERIC") — the list does not say which name belongs to which node, so this does not establish it is this node's own name
  - *Reviewer action:* Confirm the EOSC logo is visible without scrolling. Confirm the matched name is this node's own; the list supplied does not say.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "See the dedicated page on the EOSC website" -> https://eosc.eu/building-the-eosc-federation/eosc-node-bbmri-eric/
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 83 outbound link(s) on the landing page
  - main text length: 9281 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟢 PASS — The landing page links to an Acceptable Use Policy, and the target was fetched and reads like a policy document.
  - "Acceptable Use Policy" -> https://dev3.bbmri-eric.eu/acceptable-use-policy-of-bbmri-eric-services/
  - followed: https://dev3.bbmri-eric.eu/acceptable-use-policy-of-bbmri-eric-services/ -> HTTP 200, 4142 chars, title: Acceptable Use Policy of BBMRI‐ERIC Services – BBMRI-ERIC
  - policy wording found: Policy, conditions, terms
  - *Reviewer action:* Confirm it covers all the node's resources and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **5c** 🟢 PASS — The landing page does not link to a User Access Policy itself, but a page it links to does. Checklist v3.2 accepts the policy on the NLP or on intermediate pages linked by the NLP. The policy page was fetched too.
  - landing page -> https://dev3.bbmri-eric.eu/bbmri-sample-and-data-portal/ ("Find Services")
  - via https://dev3.bbmri-eric.eu/bbmri-sample-and-data-portal/: "the access policies and guidance" -> https://dev3.bbmri-eric.eu/bbmri-eric-policy-for-access-to-and-sharing-of-biological-samples-and-data/
  - *Reviewer action:* Confirm the policy covers every Node Exchange resource the landing page presents, and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **6** 🟢 PASS — The landing page links to a route identified as a helpdesk or user support.
  - "Helpdesk" -> https://dev3.bbmri-eric.eu/bbmri-helpdesk/
  - *Reviewer action:* Confirm the route reaches the node's user support. A helpdesk behind a sign-in form is still a means of contact, but note it.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en-US"
  - detected language: en (confidence 1.0)

### CERN
<https://eosc.cern/>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 5875 characters of text rendered
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 7 distinct external host(s) linked from the landing page
  - cern.ch (CERN ↗, Directory)
  - eosc-webui.rucioit.cern.ch (Rucio Data Management Scientific Data Management system providing a complete and scalable solution for managing large volumes of data across globally distributed centres.)
  - eosc.cernbox.cern.ch (CERNBox Storage Cloud sync and share service allowing users to store and share data seamlessly across all their devices.)
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - meta description: "CERN Node for the EOSC Federation - Research, Analyses, Repositories"
  - opening main text: "EOSC Federation · First wave Node The CERN EOSC Node for Open Science Integrating CERN's world-class research services and FAIR data into the European Open Science Cloud, enabling reproducible workflows, open datasets, and cross-disciplinary collaboration for researchers everywhere. Get Started Explore Services Try an Analysis What is the CERN EOSC Node? Part of the European Open Science Cloud Fed..."
  - organisation-like names found: Competence Centre; Durham University; EOSC Association
  - about page one level down: https://eosc.cern/about/cern-node#stages (HTTP 200) opening text: "The CERN Node A first-wave node of the EOSC Federation The CERN Node strengthens the EOSC Federation by providing high-TRL services and technology essential for high-energy physics and interdisciplinary research. It integrates CERN's established platforms, inc..."
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the node name on the page is the official Tripartite-approved one — it was looked for and not found in the page body, which is not proof of absence, since the <title> is not searched.
  - EOSC-referencing image asset(s): 2
  - img: EOSC Node CERN
  - img: EOSC Node CERN
  - NONE of the 20 approved name(s) for this node appear in the page body — the phrase "EOSC Node" does occur 3 times, but never followed by an approved name — note the <title> is not searched
  - *Reviewer action:* Confirm the logo is visible without scrolling, and check the node name against the Tripartite-approved list.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "CERN Node on eosc.eu ↗" -> https://eosc.eu/building-the-eosc-federation/eosc-node-cern
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 36 outbound link(s) on the landing page
  - main text length: 5483 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟢 PASS — The landing page does not link to an Acceptable Use Policy itself, but a page it links to does. Checklist v3.2 accepts the policy on the NLP or on intermediate pages linked by the NLP. The policy page was fetched too.
  - landing page -> https://eosc.cern/policies ("Policies")
  - via https://eosc.cern/policies: "Acceptable Use Policy and Conditions of Use The rules you agree to when you use the Node’s services." -> https://eosc.cern/policies/aup
  - via https://eosc.cern/services: "Acceptable Use Policy" -> https://eosc.cern/policies/aup
  - via https://eosc.cern/policies/aup: "Acceptable Use Policy — CERN Node" -> https://eosc.cern/policies/aup
  - *Reviewer action:* Confirm the policy covers every Node Exchange resource the landing page presents, and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **5c** 🟢 PASS — The landing page does not link to a User Access Policy itself, but a page it links to does. Checklist v3.2 accepts the policy on the NLP or on intermediate pages linked by the NLP. The policy page was fetched too.
  - landing page -> https://eosc.cern/policies ("Policies")
  - via https://eosc.cern/policies: "User Access Policy Who can use the services, and how you get access to them." -> https://eosc.cern/policies/uap
  - via https://eosc.cern/services: "User Access Policy" -> https://eosc.cern/policies/uap
  - via https://eosc.cern/policies/uap: "User Access Policy — CERN Node" -> https://eosc.cern/policies/uap
  - *Reviewer action:* Confirm the policy covers every Node Exchange resource the landing page presents, and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **6** 🟢 PASS — A page reached from the landing page identifies a helpdesk or user support route.
  - "Contact" -> https://eosc.cern/contact
  - followed: https://eosc.cern/contact -> HTTP 200
  - helpdesk wording on that page: Helpdesk, ticket
  - *Reviewer action:* Confirm the route reaches the node's user support.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en"
  - detected language: en (confidence 1.0)

### EOSC Node Czechia
<https://www.eosc.cz/en/about-eosc-cz/eosc-node-czechia>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 6506 characters of text rendered
  - redirects followed: 2
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 10 distinct external host(s) linked from the landing page
  - bsky.app
  - chat.ai.e-infra.cz (Sovereign LLM-as-a-Service Workflow Platform)
  - horizon.brno.openstack.cloud.e-infra.cz (OpenStack)
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - meta description: "EOSC Federation"
  - opening main text: "You are here: Home EOSC Node Czechia EOSC Node Czechia Through the Czech EOSC Node, European researchers can access computing resources, data, repositories, and secure AI and LLM tools through a single sign-on and a single point of access. Scope EOSC Node Czechia provides a national entry point to selected Czech research data, repositories, computing resources and digital services integrated into ..."
  - organisation-like names found: Masaryk University; Technical University
  - about page one level down: https://www.eosc.cz/en/about-eosc-cz/contact (HTTP 200) opening text: "You are here: Home Contact Contact Contact for media Mgr. Bc. XXXXX XXXXX correspondence Address: XXXXX@ics.muni.cz phone: +420 XXXXXX General contacts Contact: info@eosc.cz EOSC CZ Training Centre: events@eosc.cz Correspondence address of the EOSC-CZ project ..."
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the name found is this node's own — an approved name was found in the page body, but the list supplied is unscoped, so it does not say which node the name belongs to.
  - EOSC-referencing image asset(s): 1
  - img: No description
  - approved name matched from the unscoped list: "EOSC Node | Czechia" (the page writes it "EOSC Node Czechia") — the list does not say which name belongs to which node, so this does not establish it is this node's own name
  - *Reviewer action:* Confirm the EOSC logo is visible without scrolling. Confirm the matched name is this node's own; the list supplied does not say.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "DETAILED DESCRIPTION OF EOSC NODE CZECHIA" -> https://eosc.eu/building-the-eosc-federation/eosc-node-czechia
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 95 outbound link(s) on the landing page
  - main text length: 4821 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟢 PASS — The landing page links to what appears to be an Acceptable Use Policy. The link target was not fetched (it is a PDF document, which the tool does not download or read), so this is a pointer, not a verified document.
  - "AP/AUP EOSC Node Czechia" -> https://www.eosc.cz/media/4245060/aup_eosc_node_czechia-2.pdf
  - "AUP CESiD" -> https://www.cesnet.cz/gimg/default/2/0/5/3/2053-CESiD%20AUP%201.0.pdf
  - "AP/AUP EOSC Node Czechia" -> https://www.eosc.cz/media/4245060/aup_eosc_node_czechia-2.pdf
  - "AUP CESiD" -> https://www.cesnet.cz/gimg/default/2/0/5/3/2053-CESiD%20AUP%201.0.pdf
  - *Reviewer action:* Open the PDF and confirm it is an Acceptable Use Policy, in English. No --depth setting will fetch it. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **5c** 🟠 review — No pointer to a User Access Policy was found on the NLP, but it links to an Acceptable Use Policy. Checklist v3.2 allows the AUP and the UAP to be provided through the same, single document, so this may satisfy the point.
  - 95 link(s) on the landing page examined, none matching a User Access Policy
  - 12 linked page(s) read, none linking to a User Access Policy: https://www.eosc.cz/en/about-eosc-cz/contact, https://www.eosc.cz/en/projects/national-support, https://www.eosc.cz/en/about-eosc-cz, https://www.eosc.cz/en/about-eosc-cz/initiative-eosc-cz, https://www.eosc.cz/en/projects/czech-academic-and-research-discovery-services-cards ...
  - named in the text without a link: Access conditions
  - an Acceptable Use Policy: "AP/AUP EOSC Node Czechia" -> https://www.eosc.cz/media/4245060/aup_eosc_node_czechia-2.pdf
  - *Reviewer action:* Open the linked an Acceptable Use Policy and confirm it also serves as a User Access Policy for every Node Exchange resource the page presents. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **6** 🟢 PASS — The landing page links to a route identified as a helpdesk or user support.
  - "support@eosc.cz" -> mailto:support@eosc.cz
  - "support@eosc.cz" -> mailto:support@eosc.cz
  - *Reviewer action:* Confirm the route reaches the node's user support. A helpdesk behind a sign-in form is still a means of contact, but note it.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en"
  - detected language: en (confidence 1.0)

### EOSC DTO (D4Science)
<https://eosc-dto.d4science.org/>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 16019 characters of text rendered
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 33 distinct external host(s) linked from the landing page
  - aquarius-ri.eu (Project information)
  - doi.org (EOSC-Marine Horizon Europe project (2026-2029), EOSC-Marine project)
  - eosc-dto.eu (Node website)
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - opening main text: "A thematic node of the European Open Science Cloud EOSC Node | European Digital Twin Ocean Federating marine data, research environments, analytical services and computing resources for collaborative, FAIR and reproducible ocean science. Sign in with EOSC AAI Explore Resource Catalogue Explore Services Explore Research Environments This Node Landing Page is publicly accessible without login. Prote..."
  - organisation-like names found: AUP Consortium; AWI CINECA CMCC EGI Foundation; CNR; ERIC; European Research Executive Agency; Italy. CNR
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the name found is this node's own — an approved name was found in the page body, but the list supplied is unscoped, so it does not say which node the name belongs to.
  - EOSC-referencing image asset(s): 2
  - img: EOSC Federation
  - img: Official logo of EOSC Node European Digital Twin Ocean
  - approved name matched from the unscoped list: "EOSC Node | European DTO" (the page writes it "EOSC Node European DTO") — the list does not say which name belongs to which node, so this does not establish it is this node's own name
  - *Reviewer action:* Confirm the EOSC logo is visible without scrolling. Confirm the matched name is this node's own; the list supplied does not say.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "View the dedicated Node page on eosc.eu →" -> https://eosc.eu/building-the-eosc-federation/eosc-node-digital-twin-of-the-ocean
  - "Open the official Node entry →" -> https://eosc.eu/building-the-eosc-federation/eosc-node-digital-twin-of-the-ocean
  - "Node page in EOSC Federation" -> https://eosc.eu/building-the-eosc-federation/eosc-node-digital-twin-of-the-ocean
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 91 outbound link(s) on the landing page
  - main text length: 12525 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟢 PASS — The landing page links to an Acceptable Use Policy, and the target was fetched and reads like a policy document.
  - "D4Science Access and Acceptable Use Policy" -> https://www.d4science.org/policies/access-and-acceptable-use
  - "AUP" -> https://www.d4science.org/policies/access-and-acceptable-use
  - followed: https://www.d4science.org/policies/access-and-acceptable-use -> HTTP 200, 5461 chars, title: Access and Acceptable Use Policy | D4Science
  - policy wording found: Policy, Responsib, authorized, comply
  - *Reviewer action:* Confirm it covers all the node's resources and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **5c** 🟢 PASS — The landing page does not link to a User Access Policy itself, but a page it links to does. Checklist v3.2 accepts the policy on the NLP or on intermediate pages linked by the NLP. The policy page was fetched too.
  - landing page -> https://eosc-dto.d4science.org/catalogue ("Catalogue")
  - via https://eosc-dto.d4science.org/catalogue: "AUP and access policy" -> https://www.d4science.org/policies/access-and-acceptable-use
  - via https://eosc-dto.d4science.org/service-catalogue: "AUP and access policy" -> https://www.d4science.org/policies/access-and-acceptable-use
  - *Reviewer action:* Confirm the policy covers every Node Exchange resource the landing page presents, and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **6** 🟢 PASS — The landing page links to a route identified as a helpdesk or user support.
  - "Open a Node helpdesk request" -> https://support.d4science.org/projects/eosc-node-eu-dto-support/issues/new?issue%5Bassigned_to_id%5D=24684
  - "Helpdesk" -> https://support.d4science.org/projects/eosc-node-eu-dto-support/issues/new?issue%5Bassigned_to_id%5D=24684
  - *Reviewer action:* Confirm the route reaches the node's user support. A helpdesk behind a sign-in form is still a means of contact, but note it.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en-US"
  - detected language: en (confidence 1.0)

### Data Terra
<https://www.earth-data.eu/>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 4166 characters of text rendered
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 4 distinct external host(s) linked from the landing page
  - earth-data-community.github.io (Acceptable Use Policy, Documentation, User Access Policy)
  - open-science-cloud.ec.europa.eu (EOSC EU Node)
  - www.data-terra.org (Data Terra)
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - opening main text: "Welcome to EOSC thematic node for Earth system, biodiversity and environmental sciences A digital gateway to FAIR-ready, multi-source data and cross-domain services supported by high-performance computing facilities Explore Our Resources Learn more Powered by Search for EOSC Node Data Terra resources Search a dataset, a service… Search Browse by resource categories Research Products Discover and a..."
  - organisation-like names found: EOSC Federation EOSC Association
  - about page one level down: https://www.earth-data.eu/about/ (HTTP 200) opening text: "A thematic node within the European Open Science Cloud dedicated to Earth system, biodiversity, and environmental sciences About EOSC Node Data Terra Partnership landscape Node Coordination Governance and EOSC alignment Scope and users Architecture overview Ab..."
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the name found is this node's own — an approved name was found in the page body, but the list supplied is unscoped, so it does not say which node the name belongs to.
  - EOSC-referencing image asset(s): 2
  - img: default-logo
  - img: EOSCNodeDataTerra_ColourNeg.svg
  - approved name matched from the unscoped list: "EOSC Node | Data Terra" (the page writes it "EOSC Node Data Terra") — the list does not say which name belongs to which node, so this does not establish it is this node's own name
  - *Reviewer action:* Confirm the EOSC logo is visible without scrolling. Confirm the matched name is this node's own; the list supplied does not say.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "Node entry in EOSC Federation" -> https://eosc.eu/building-the-eosc-federation/eosc-node-data-terra
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 55 outbound link(s) on the landing page
  - main text length: 3712 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟢 PASS — The landing page links to what appears to be an Acceptable Use Policy. The link target was not fetched (it is on another site, which the tool does not follow), so this is a pointer, not a verified document.
  - "Acceptable Use Policy" -> https://earth-data-community.github.io/docs-website/docs/EOSC-Node-Data-Terra/policies/acceptable-use-policy/
  - *Reviewer action:* Open the link and confirm the target really is an Acceptable Use Policy, in English. No --depth setting will fetch it. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **5c** 🟢 PASS — The landing page links to what appears to be a User Access Policy. The link target was not fetched (it is on another site, which the tool does not follow), so this is a pointer, not a verified document.
  - "User Access Policy" -> https://earth-data-community.github.io/docs-website/docs/EOSC-Node-Data-Terra/policies/user-access/
  - *Reviewer action:* Open the link and confirm the target really is a User Access Policy, in English. No --depth setting will fetch it. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **6** 🟢 PASS — The landing page links to a route identified as a helpdesk or user support.
  - "helpdesk@earth-data.eu" -> mailto:helpdesk@earth-data.eu
  - "helpdesk@earth-data.eu" -> mailto:helpdesk@earth-data.eu
  - *Reviewer action:* Confirm the route reaches the node's user support. A helpdesk behind a sign-in form is still a means of contact, but note it.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en-GB"
  - detected language: en (confidence 1.0)

### EOSC Finland
<https://eosc.fi/>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 3992 characters of text rendered
  - redirects followed: 1
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 8 distinct external host(s) linked from the landing page
  - csc.fi (Detailed contact information (External link), Directions (External link), Main website – csc.fi (External link))
  - docs.csc.fi (Docs CSC - User guides (External link), User guides – docs.csc.fi (External link))
  - my.csc.fi (MyCSC - User portal (External link), User portal – my.csc.fi (External link))
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - opening main text: "Welcome to EOSC Node Finland About EOSC Node Finland EOSC AAI Technical Guidelines Node Policies Node Privacy Notice Service Description For organisations Onboarding Guidelines For researchers The EOSC Federation EOSC AAI – your gateway to European research Use cases Community EOSC Finnish Forum Open Science EOSC Working Group Competence Data Stewards Training Contact Services and resources Welcom..."
  - organisation-like names found: CSC; Copyright CSC; Docs CSC; IT Center; Policies CSC; Purchasing CSC
  - about page one level down: https://research.csc.fi/eosc-the-finnish-candidate-node/about/eosc-node-finland/node-policies/ (HTTP 200) opening text: "Welcome to EOSC Node Finland About EOSC Node Finland EOSC AAI Technical Guidelines Node Policies Node Privacy Notice Service Description For organisations Onboarding Guidelines For researchers The EOSC Federation EOSC AAI – your gateway to European research Us..."
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the name found is this node's own — an approved name was found in the page body, but the list supplied is unscoped, so it does not say which node the name belongs to.
  - EOSC-referencing image asset(s): 2
  - img: eosc-banner.jpg
  - img: EOSCNode_Finland-1-1-scaled.jpg
  - approved name matched from the unscoped list: "EOSC Node | Finland" (the page writes it "EOSC Node Finland") — the list does not say which name belongs to which node, so this does not establish it is this node's own name
  - *Reviewer action:* Confirm the EOSC logo is visible without scrolling. Confirm the matched name is this node's own; the list supplied does not say.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "EOSC Node Finland (External link)" -> https://eosc.eu/building-the-eosc-federation/eosc-node-finland
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 105 outbound link(s) on the landing page
  - main text length: 1571 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟢 PASS — The landing page links to an Acceptable Use Policy, and the target was fetched and reads like a policy document.
  - "Terms of use" -> https://research.csc.fi/terms-of-use/
  - "Personal Data Processing Agreement" -> https://research.csc.fi/terms-of-use/data-processing-agreement/
  - followed: https://research.csc.fi/terms-of-use/ -> HTTP 200, 19432 chars, title: Terms of use - Services for Research
  - policy wording found: Terms, comply, conditions, permitted
  - *Reviewer action:* Confirm it covers all the node's resources and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **5c** 🟢 PASS — The landing page links to a User Access Policy, and the target was fetched and reads like a policy document.
  - "User Access Policy and the Acceptable Use Policy" -> https://research.csc.fi/eosc-the-finnish-candidate-node/about/eosc-node-finland/node-policies/
  - followed: https://research.csc.fi/eosc-the-finnish-candidate-node/about/eosc-node-finland/node-policies/ -> HTTP 200, 2671 chars, title: Node Policies - Services for Research
  - policy wording found: Policy, terms
  - *Reviewer action:* Confirm it covers all the node's resources and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **6** 🟢 PASS — The landing page links to a route identified as a helpdesk or user support.
  - "Service Desk" -> https://research.csc.fi/support
  - "Service Desk" -> https://research.csc.fi/support
  - *Reviewer action:* Confirm the route reaches the node's user support. A helpdesk behind a sign-in form is still a means of contact, but note it.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en-US"
  - detected language: en (confidence 1.0)

### PaNOSC
<https://panosc.eu/panosc-eosc-node>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 8152 characters of text rendered
  - redirects followed: 1
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 38 distinct external host(s) linked from the landing page
  - api.whatsapp.com
  - archive.materialscloud.org (Materials Cloud Archive)
  - data.cells.es (ALBA synchrotron Data Portal)
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - opening main text: "Menu About About PaNOSC Node PaNOSC project (2018-2022) European Research Infrastructures FAIR Principles Contact Science Cluster About Members Services Photon and Neutron Competence Centre PaNOSC data policy framework PaN OSCARS funded projects PaNOSC Node About Services Training Project (2018-2022) Services Data E-learning platform Use Cases Video Women in science Materials Branding Material Pub..."
  - organisation-like names found: Lund University; Neutron Competence Centre; Paul Scherrer Institute
  - about page one level down: https://www.panosc.eu/about-panosc/ (HTTP 200) opening text: "Menu About About PaNOSC Node PaNOSC project (2018-2022) European Research Infrastructures FAIR Principles Contact Science Cluster About Members Services Photon and Neutron Competence Centre PaNOSC data policy framework PaN OSCARS funded projects PaNOSC Node Ab..."
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the node name on the page is the official Tripartite-approved one — it was looked for and not found in the page body, which is not proof of absence, since the <title> is not searched.
  - EOSC-referencing image asset(s): 2
  - img: EOSC Federation User Forum
  - img: European Open Science Cloud
  - NONE of the 20 approved name(s) for this node appear in the page body — the phrase "EOSC Node" does occur 2 times, but never followed by an approved name — note the <title> is not searched
  - *Reviewer action:* Confirm the logo is visible without scrolling, and check the node name against the Tripartite-approved list.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "PaNOSC Node" -> https://eosc.eu/building-the-eosc-federation/eosc-node-panosc
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 131 outbound link(s) on the landing page
  - main text length: 8152 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟠 review — No pointer to an Acceptable Use Policy was found on the NLP, but it links to a User Access Policy. Checklist v3.2 allows the AUP and the UAP to be provided through the same, single document, so this may satisfy the point.
  - 131 link(s) on the landing page examined, none matching an Acceptable Use Policy
  - 9 linked page(s) read, none linking to an Acceptable Use Policy: https://www.panosc.eu/panosc-eosc-node/panosc-node-user-policies/, https://www.panosc.eu/contact/, https://www.panosc.eu/about-panosc/, https://www.panosc.eu/about-european-research-infrastructures/, https://www.panosc.eu/data/panosc-data-policy-framework/ ...
  - a User Access Policy: "Acceptable User Policy + User Access Policy" -> https://www.panosc.eu/panosc-eosc-node/panosc-node-user-policies/
  - a User Access Policy via https://www.panosc.eu/panosc-eosc-node/panosc-node-user-policies/: "PaNOSC Node User Policies - Panosc" -> https://www.panosc.eu/panosc-eosc-node/panosc-node-user-policies/
  - *Reviewer action:* Open the linked a User Access Policy and confirm it also serves as an Acceptable Use Policy for every Node Exchange resource the page presents. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **5c** 🟢 PASS — The landing page links to a User Access Policy, and the target was fetched and reads like a policy document.
  - "Acceptable User Policy + User Access Policy" -> https://www.panosc.eu/panosc-eosc-node/panosc-node-user-policies/
  - followed: https://www.panosc.eu/panosc-eosc-node/panosc-node-user-policies/ -> HTTP 200, 6664 chars, title: PaNOSC Node User Policies - Panosc
  - policy wording found: Prohibit, policy, responsib
  - *Reviewer action:* Confirm it covers all the node's resources and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **6** 🟢 PASS — The landing page links to a route identified as a helpdesk or user support.
  - "Create PaNOSC Helpdesk ticket" -> mailto:panosc-helpdesk@scc.kit.edu
  - "Create PaNOSC Helpdesk ticket" -> mailto:panosc-helpdesk@scc.kit.edu
  - *Reviewer action:* Confirm the route reaches the node's user support. A helpdesk behind a sign-in form is still a means of contact, but note it.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en-GB"
  - detected language: en (confidence 1.0)

### EUDAT
<https://portal.eudat.eu/>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 3339 characters of text rendered
  - redirects followed: 1
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 3 distinct external host(s) linked from the landing page
  - docs.eudat.eu (Browse the guides)
  - eudat.eu (Open the full catalogue on eudat.eu)
  - www.eudat.eu (Acceptable Use Policy, Accessibility Statement, FAQs)
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - opening main text: "Part of the EOSC Federation FAIR data management for every research community Built for researchers, research infrastructures, projects and consortia, data stewards, and service providers. Find the right service Read the user guides View the dedicated Node page on eosc.eu..."
  - organisation-like names found: EUDAT Ltd
  - about page one level down: https://www.eudat.eu/about (HTTP 200) opening text: "EUDAT is one of the largest infrastructures of integrated data services and resources supporting research in Europe . It is sustained by a network of several European research organisations, data and computing centres that renewed their commitment to EUDAT by ..."
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the name found is this node's own — an approved name was found in the page body, but the list supplied is unscoped, so it does not say which node the name belongs to.
  - EOSC-referencing image asset(s): 5
  - img: EOSC
  - img: EOSC Node
  - img: EOSC Node EUDAT
  - *Reviewer action:* Confirm the EOSC logo is visible without scrolling. Confirm the matched name is this node's own; the list supplied does not say.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "View the dedicated Node page on eosc.eu" -> https://eosc.eu/building-the-eosc-federation/eosc-node-eudat
  - "EOSC Node EUDAT" -> https://eosc.eu/building-the-eosc-federation/eosc-node-eudat
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 20 outbound link(s) on the landing page
  - main text length: 272 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟢 PASS — The landing page links to an Acceptable Use Policy, and the target was fetched and reads like a policy document.
  - "Acceptable Use Policy" -> https://www.eudat.eu/eudat-cdi-aup
  - followed: https://www.eudat.eu/eudat-cdi-aup -> HTTP 200, 3101 chars, title: Acceptable Use Policy and Conditions of Use | EUDAT
  - policy wording found: Conditions, You shall, permitted, policy
  - *Reviewer action:* Confirm it covers all the node's resources and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **5c** 🟢 PASS — The landing page links to a User Access Policy, and the target was fetched and reads like a policy document.
  - "User Access Policy" -> https://www.eudat.eu/eudat-cdi-uap
  - followed: https://www.eudat.eu/eudat-cdi-uap -> HTTP 200, 9108 chars, title: User Access Policy | EUDAT
  - policy wording found: authorised, comply, conditions, must not
  - *Reviewer action:* Confirm it covers all the node's resources and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **6** 🟢 PASS — The landing page links to a route identified as a helpdesk or user support.
  - "Open a request" -> https://portal.eudat.eu/helpdesk
  - "Projects and service providers: contact EUDAT" -> https://portal.eudat.eu/helpdesk
  - *Reviewer action:* Confirm the route reaches the node's user support. A helpdesk behind a sign-in form is still a means of contact, but note it.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en"
  - detected language: en (confidence 1.0)

### EGI
<https://www.egi.eu/egi-node>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 7766 characters of text rendered
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 7 distinct external host(s) linked from the landing page
  - bsky.app
  - cdn.egi.eu (EGI User Access Policy (UAP))
  - doi.org (Handbook)
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - opening main text: "EGI for EOSC EGI Node Operated by the EGI Foundation on behalf of the EGI Federation, the Node provides scalable compute, storage, data management and advanced digital research services for data-intensive science. It delivers EOSC Core and Federating Capabilities including AAI, catalogue, monitoring, accounting, helpdesk and application deployment management, while supporting multi-node use cases ..."
  - organisation-like names found: About About Us EGI Foundation; About EGI Foundation; EGI Digital Innovation Hub Foundation; EGI Foundation; EGI Infrastructure EGI Community Foundation; EOSC Association
  - about page one level down: https://www.egi.eu/about/ (HTTP 200) opening text: "EGI: Open Ecosystem for Research and Innovation We support data-intensive research with a wide range of advanced computing services EGI is the federation of computing and storage resource providers united by a mission of delivering advanced computing and data ..."
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the node name on the page is the official Tripartite-approved one — it was looked for and not found in the page body, which is not proof of absence, since the <title> is not searched.
  - EOSC-referencing image asset(s): 1
  - img: EOSC Node EGI in operation
  - NONE of the 20 approved name(s) for this node appear in the page body — the phrase "EOSC Node" does occur 3 times, but never followed by an approved name — note the <title> is not searched
  - *Reviewer action:* Confirm the logo is visible without scrolling, and check the node name against the Tripartite-approved list.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "EGI EOSC Node on EOSC Association's website" -> https://eosc.eu/building-the-eosc-federation/eosc-node-egi
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 192 outbound link(s) on the landing page
  - main text length: 5530 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟢 PASS — The landing page links to an Acceptable Use Policy, and the target was fetched and reads like a policy document.
  - "Acceptable Use Policy and Conditions of Use (AUP)" -> https://www.egi.eu/terms-of-use
  - "terms of use" -> https://www.egi.eu/terms-of-use/
  - followed: https://www.egi.eu/terms-of-use -> HTTP 200, 2362 chars, title: Terms of Use - EGI
  - policy wording found: Conditions, Policy, Terms, You shall
  - *Reviewer action:* Confirm it covers all the node's resources and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **5c** 🟢 PASS — The landing page links to what appears to be a User Access Policy. The link target was not fetched (it is a PDF document, which the tool does not download or read), so this is a pointer, not a verified document.
  - "EGI User Access Policy (UAP)" -> https://cdn.egi.eu/app/uploads/2026/09/EGI-User-Access-Policy-v1.0.pdf
  - *Reviewer action:* Open the PDF and confirm it is a User Access Policy, in English. No --depth setting will fetch it. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **6** 🟢 PASS — The landing page links to a route identified as a helpdesk or user support.
  - "EGI EOSC Node Helpdesk" -> mailto:helpdesk@ggus.org
  - "EGI EOSC Node Helpdesk" -> mailto:helpdesk@ggus.org
  - *Reviewer action:* Confirm the route reaches the node's user support. A helpdesk behind a sign-in form is still a means of contact, but note it.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en"
  - detected language: en (confidence 1.0)

### GÉANT
<https://geant.org/geant-eosc-node/>

- **1** <img src="firewall-icon.png" alt="" height="16"> **Firewall** — HTTP 403: the site answered with a bot-protection challenge (Cloudflare's "Performing security verification" page) instead of the landing page. The server is up and responding, but the challenge is all this tool was shown, so nothing can be asserted about this point, either way.
  - HTTP 403
  - page title: 'Just a moment...'
  - challenge wording seen: Just a moment, Performing security verification, verifies you are not a bot, ?ki-cf-, Cloudflare
  - final URL: https://geant.org/geant-eosc-node/?ki-cf-botcl=1
  - *Reviewer action:* Open the URL in a normal browser and assess the page by hand; a later run may be served the page.
- **1R** <img src="firewall-icon.png" alt="" height="16"> **Firewall** — HTTP 403: the site answered with a bot-protection challenge (Cloudflare's "Performing security verification" page) instead of the landing page. The server is up and responding, but the challenge is all this tool was shown, so nothing can be asserted about this point, either way.
  - HTTP 403
  - page title: 'Just a moment...'
  - challenge wording seen: Just a moment, Performing security verification, verifies you are not a bot, ?ki-cf-, Cloudflare
  - final URL: https://geant.org/geant-eosc-node/?ki-cf-botcl=1
  - *Reviewer action:* Open the URL in a normal browser and assess the page by hand; a later run may be served the page.
- **2** <img src="firewall-icon.png" alt="" height="16"> **Firewall** — HTTP 403: the site answered with a bot-protection challenge (Cloudflare's "Performing security verification" page) instead of the landing page. The server is up and responding, but the challenge is all this tool was shown, so nothing can be asserted about this point, either way.
  - HTTP 403
  - page title: 'Just a moment...'
  - challenge wording seen: Just a moment, Performing security verification, verifies you are not a bot, ?ki-cf-, Cloudflare
  - final URL: https://geant.org/geant-eosc-node/?ki-cf-botcl=1
  - *Reviewer action:* Open the URL in a normal browser and assess the page by hand; a later run may be served the page.
- **3** <img src="firewall-icon.png" alt="" height="16"> **Firewall** — HTTP 403: the site answered with a bot-protection challenge (Cloudflare's "Performing security verification" page) instead of the landing page. The server is up and responding, but the challenge is all this tool was shown, so nothing can be asserted about this point, either way.
  - HTTP 403
  - page title: 'Just a moment...'
  - challenge wording seen: Just a moment, Performing security verification, verifies you are not a bot, ?ki-cf-, Cloudflare
  - final URL: https://geant.org/geant-eosc-node/?ki-cf-botcl=1
  - *Reviewer action:* Open the URL in a normal browser and assess the page by hand; a later run may be served the page.
- **4** <img src="firewall-icon.png" alt="" height="16"> **Firewall** — HTTP 403: the site answered with a bot-protection challenge (Cloudflare's "Performing security verification" page) instead of the landing page. The server is up and responding, but the challenge is all this tool was shown, so nothing can be asserted about this point, either way.
  - HTTP 403
  - page title: 'Just a moment...'
  - challenge wording seen: Just a moment, Performing security verification, verifies you are not a bot, ?ki-cf-, Cloudflare
  - final URL: https://geant.org/geant-eosc-node/?ki-cf-botcl=1
  - *Reviewer action:* Open the URL in a normal browser and assess the page by hand; a later run may be served the page.
- **5a** <img src="firewall-icon.png" alt="" height="16"> **Firewall** — HTTP 403: the site answered with a bot-protection challenge (Cloudflare's "Performing security verification" page) instead of the landing page. The server is up and responding, but the challenge is all this tool was shown, so nothing can be asserted about this point, either way.
  - HTTP 403
  - page title: 'Just a moment...'
  - challenge wording seen: Just a moment, Performing security verification, verifies you are not a bot, ?ki-cf-, Cloudflare
  - final URL: https://geant.org/geant-eosc-node/?ki-cf-botcl=1
  - *Reviewer action:* Open the URL in a normal browser and assess the page by hand; a later run may be served the page.
- **5b** <img src="firewall-icon.png" alt="" height="16"> **Firewall** — HTTP 403: the site answered with a bot-protection challenge (Cloudflare's "Performing security verification" page) instead of the landing page. The server is up and responding, but the challenge is all this tool was shown, so nothing can be asserted about this point, either way.
  - HTTP 403
  - page title: 'Just a moment...'
  - challenge wording seen: Just a moment, Performing security verification, verifies you are not a bot, ?ki-cf-, Cloudflare
  - final URL: https://geant.org/geant-eosc-node/?ki-cf-botcl=1
  - *Reviewer action:* Open the URL in a normal browser and assess the page by hand; a later run may be served the page.
- **5c** <img src="firewall-icon.png" alt="" height="16"> **Firewall** — HTTP 403: the site answered with a bot-protection challenge (Cloudflare's "Performing security verification" page) instead of the landing page. The server is up and responding, but the challenge is all this tool was shown, so nothing can be asserted about this point, either way.
  - HTTP 403
  - page title: 'Just a moment...'
  - challenge wording seen: Just a moment, Performing security verification, verifies you are not a bot, ?ki-cf-, Cloudflare
  - final URL: https://geant.org/geant-eosc-node/?ki-cf-botcl=1
  - *Reviewer action:* Open the URL in a normal browser and assess the page by hand; a later run may be served the page.
- **6** <img src="firewall-icon.png" alt="" height="16"> **Firewall** — HTTP 403: the site answered with a bot-protection challenge (Cloudflare's "Performing security verification" page) instead of the landing page. The server is up and responding, but the challenge is all this tool was shown, so nothing can be asserted about this point, either way.
  - HTTP 403
  - page title: 'Just a moment...'
  - challenge wording seen: Just a moment, Performing security verification, verifies you are not a bot, ?ki-cf-, Cloudflare
  - final URL: https://geant.org/geant-eosc-node/?ki-cf-botcl=1
  - *Reviewer action:* Open the URL in a normal browser and assess the page by hand; a later run may be served the page.
- **7** <img src="firewall-icon.png" alt="" height="16"> **Firewall** — HTTP 403: the site answered with a bot-protection challenge (Cloudflare's "Performing security verification" page) instead of the landing page. The server is up and responding, but the challenge is all this tool was shown, so nothing can be asserted about this point, either way.
  - HTTP 403
  - page title: 'Just a moment...'
  - challenge wording seen: Just a moment, Performing security verification, verifies you are not a bot, ?ki-cf-, Cloudflare
  - final URL: https://geant.org/geant-eosc-node/?ki-cf-botcl=1
  - *Reviewer action:* Open the URL in a normal browser and assess the page by hand; a later run may be served the page.

### EOSC Node Poland
<https://eosc.pl/>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 5321 characters of text rendered
  - redirects followed: 1
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 12 distinct external host(s) linked from the landing page
  - creativecommons.org (Public domain)
  - data.eosc.pl (Work with data)
  - en.uw.edu.pl (University of Warsaw)
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - opening main text: "EOSC Node in operation Polish Open Science Platform Access Polish and European open science resources in one place. All Resources Datasets Publications Software Services Data sources Providers Interoperability Guidelines Browse Exact match What can you explore on our platform? Explore the catalogue Find the resources you need quickly and easily. Simple and intuitive discovery Filters tailored to y..."
  - organisation-like names found: API Partners National Science Centre; EOSC Association EOSC Association; Institute; Interdisciplinary Centre; Networking Center; Technology University
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the name found is this node's own — an approved name was found in the page body, but the list supplied is unscoped, so it does not say which node the name belongs to.
  - EOSC-referencing image asset(s): 6
  - img: EOSC Node in operation
  - img: EOSC Beyond
  - img: eosc.gov.pl
  - *Reviewer action:* Confirm the EOSC logo is visible without scrolling. Confirm the matched name is this node's own; the list supplied does not say.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "EOSC Node Poland Learn more about the EOSC Node Poland and its role in providing a FAIR digital research environment for researchers, integrating national digital resources and services into EOSC." -> https://eosc.eu/building-the-eosc-federation/eosc-node-poland/
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 34 outbound link(s) on the landing page
  - main text length: 4903 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟢 PASS — The landing page links to an Acceptable Use Policy, and the target was fetched and reads like a policy document.
  - "Acceptable Use Policy" -> https://eosc.pl/terms-of-use
  - followed: https://eosc.pl/terms-of-use -> HTTP 200, 6530 chars, title: Polish Open Science Platform
  - policy wording found: Conditions, Policy, You shall, authorized
  - *Reviewer action:* Confirm it covers all the node's resources and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **5c** 🟢 PASS — The landing page links to a User Access Policy, and the target was fetched and reads like a policy document.
  - "User Access Policy" -> https://eosc.pl/privacy-policy
  - followed: https://eosc.pl/privacy-policy -> HTTP 200, 15025 chars, title: Polish Open Science Platform
  - policy wording found: Policy, You may, comply, prohibit
  - *Reviewer action:* Confirm it covers all the node's resources and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **6** 🟢 PASS — A page reached from the landing page identifies a helpdesk or user support route.
  - "contact@eosc.pl" -> mailto:contact@eosc.pl
  - "contact@eosc.pl" -> mailto:contact@eosc.pl
  - followed: https://eosc.pl/search/software?q=*&standard=true&exact=false&radioValueAuthor=A&radioValueExact=A&radioValueTitle=A&radioValueKeyword=A -> HTTP 200
  - helpdesk wording on that page: Helpdesk
  - *Reviewer action:* Confirm the route reaches the node's user support.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en"
  - detected language: en (confidence 1.0)

### EOSC Node Italy
<https://eosc.it/>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 14145 characters of text rendered
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 9 distinct external host(s) linked from the landing page
  - ec.europa.eu (EU H2020 programme)
  - support.d4science.org (Helpdesk, Open the support portal)
  - www.cineca.it (CINECA)
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - opening main text: "Italy's national node of the European Open Science Cloud Italy EOSC Node | Italy Federating Italian research data, high-performance computing, cloud infrastructure and digital services for FAIR, secure and cross-disciplinary science in Europe. Sign in with EOSC AAI Explore the Node Catalogue Explore Node resources This Node Landing Page is publicly accessible without login. Protected resources mus..."
  - organisation-like names found: CNR; Italian Research Center
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the name found is this node's own — an approved name was found in the page body, but the list supplied is unscoped, so it does not say which node the name belongs to.
  - EOSC-referencing image asset(s): 4
  - img: EOSC Node | Italy
  - img: EOSC Federation
  - img: Official EOSC Node Italy logo
  - *Reviewer action:* Confirm the EOSC logo is visible without scrolling. Confirm the matched name is this node's own; the list supplied does not say.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "View the dedicated Node page on eosc.eu →" -> https://eosc.eu/building-the-eosc-federation/eosc-node-italy
  - "Read the official scientific-impact descriptions on eosc.eu →" -> https://eosc.eu/building-the-eosc-federation/eosc-node-italy
  - "Open the official Node entry →" -> https://eosc.eu/building-the-eosc-federation/eosc-node-italy
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 61 outbound link(s) on the landing page
  - main text length: 13959 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟢 PASS — The landing page links to an Acceptable Use Policy, and the target was fetched and reads like a policy document.
  - "Read the D4Science AUP →" -> https://www.d4science.org/policies/access-and-acceptable-use
  - "Infrastructure AUP/UAP" -> https://www.d4science.org/policies/access-and-acceptable-use
  - followed: https://eosc.it/terms-of-use -> HTTP 200, 8785 chars, title: EOSC Node | Italy - Terms of Use
  - policy wording found: Terms, comply, conditions, policy
  - *Reviewer action:* Confirm it covers all the node's resources and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **5c** 🟢 PASS — The landing page links to what appears to be a User Access Policy. One such link is broken (HTTP 404), but others point elsewhere. Their target was not fetched (it is on another site, which the tool does not follow), so this is a pointer, not a verified document.
  - "Infrastructure AUP/UAP" -> https://www.d4science.org/policies/access-and-acceptable-use
  - "Infrastructure AUP/UAP" -> https://www.d4science.org/policies/access-and-acceptable-use
  - "AUP/UAP" -> https://www.d4science.org/policies/access-and-acceptable-use
  - broken: "Review resource access conditions →" -> https://eosc.it/catalogue-eoscnoteit-cloud -> HTTP 404
  - *Reviewer action:* Fix or repoint the broken link. Open the link and confirm the target really is a User Access Policy, in English. No --depth setting will fetch it. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **6** 🟢 PASS — The landing page links to a route identified as a helpdesk or user support.
  - "Open the support portal" -> https://support.d4science.org/projects/eoscnode-it-support/issues/new?issue%5Bassigned_to_id%5D=24703
  - "Helpdesk" -> https://support.d4science.org/projects/eoscnode-it-support/issues/new?issue%5Bassigned_to_id%5D=24703
  - *Reviewer action:* Confirm the route reaches the node's user support. A helpdesk behind a sign-in form is still a means of contact, but note it.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en-US"
  - detected language: en (confidence 1.0)

### EOSC Node Slovakia
<https://eosc.sk/>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 8466 characters of text rendered
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 19 distinct external host(s) linked from the landing page
  - app.crepc.sk (CREPČ The Central Registry of Publications of Universities in the Slovak Republic [Slovak only])
  - app.creuc.sk (CREUČ The Central Registry of Artistic Activity of Universities in the Slovak Republic [Slovak only])
  - cvtisr.sk (CVTI SR Portal, CVTI SR WEB)
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - meta description: "EOSC Node Slovakia - entry point to research resources and services of the Slovak national EOSC node."
  - opening main text: "Services Resources Use Cases Helpdesk Monitoring About Services Resources Use Cases Helpdesk Monitoring About EN / SK SSO login with EOSC SK AAI The production environment of EOSC SK AAI is deployed and validated. It provides single sign-on for the node based on the EOSC AAI architecture. Login will not be started from this page: it will be offered directly at the selected services as they are con..."
  - organisation-like names found: Comenius University; Contact Slovak Centre; European Open Science Cloud Association; Matej Bel University; Slovak Centre; Technical University
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the name found is this node's own — an approved name was found in the page body, but the list supplied is unscoped, so it does not say which node the name belongs to.
  - EOSC-referencing image asset(s): 5
  - img: EOSC
  - img: Service catalogue sc.eosc.sk
  - img: EOSC
  - *Reviewer action:* Confirm the EOSC logo is visible without scrolling. Confirm the matched name is this node's own; the list supplied does not say.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "EOSC Node Slovakia (EOSC-A)" -> https://eosc.eu/building-the-eosc-federation/eosc-node-slovakia
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 46 outbound link(s) on the landing page
  - main text length: 8466 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟢 PASS — The landing page links to what appears to be an Acceptable Use Policy. The link target was not fetched (it is a PDF document, which the tool does not download or read), so this is a pointer, not a verified document.
  - "Terms of Use (incl. AUP and UAP)" -> https://eosc.sk/docs/eosc_sk_tou.pdf
  - *Reviewer action:* Open the PDF and confirm it is an Acceptable Use Policy, in English. No --depth setting will fetch it. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **5c** 🟢 PASS — The landing page links to what appears to be a User Access Policy. The link target was not fetched (it is a PDF document, which the tool does not download or read), so this is a pointer, not a verified document.
  - "Terms of Use (incl. AUP and UAP)" -> https://eosc.sk/docs/eosc_sk_tou.pdf
  - *Reviewer action:* Open the PDF and confirm it is a User Access Policy, in English. No --depth setting will fetch it. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **6** 🟢 PASS — The landing page links to a route identified as a helpdesk or user support.
  - "Open helpdesk" -> https://hd.eosc.sk
  - "HELPDESK" -> https://hd.eosc.sk
  - *Reviewer action:* Confirm the route reaches the node's user support. A helpdesk behind a sign-in form is still a means of contact, but note it.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en"
  - detected language: en (confidence 1.0)

### Life Sciences Connect
<https://eosc-lifesciences-connect.eu/home>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 2499 characters of text rendered
  - redirects followed: 3
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 5 distinct external host(s) linked from the landing page
  - aria.services (ARIA)
  - elixir-europe.org (ELIXIR)
  - instruct-eric.org (Instruct-ERIC)
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - opening main text: "The EOSC Life Sciences Connect Node brings together four world-leading European Research Infrastructures to form a thematic Life Science Node within the European Open Science Cloud (EOSC) Federation: ELIXIR : A distributed life science data infrastructure, bringing together 600+ services including databases, software and workflows, training, standards, data management and compute. EMBL : Europe’s ..."
  - organisation-like names found: ERIC; Euro-BioImaging ERIC
  - about page one level down: https://eosc-lifesciences-connect.eu/about (HTTP 200) opening text: "About the LSC Node About the Life Sciences Connect Node Life science research generates vast, complex, and diverse data — from molecular structures and biological images to genomic sequences and biodiversity observations. These data are produced across distrib..."
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — No EOSC-referencing image asset was found in the markup. This is NOT proof of absence: a logo shown as a CSS background image, an SVG sprite reference, or a file named without "eosc" would all be missed by this check.
  - 4 image/SVG element(s) examined, none referencing EOSC
  - mentions of EOSC in page text: 10
  - NONE of the 20 approved name(s) for this node appear in the page body — note the <title> is not searched
  - *Reviewer action:* Look at the page (or its screenshot) and confirm whether an EOSC logo is visibly displayed.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "our dedicated page on the EOSC Federation website" -> https://eosc.eu/building-the-eosc-federation/eosc-node-life-sciences-connect
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 13 outbound link(s) on the landing page
  - main text length: 2312 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟢 PASS — The landing page links to an Acceptable Use Policy, and the target was fetched and reads like a policy document.
  - "AUP and UAP" -> https://eosc-lifesciences-connect.eu/aup-and-uap
  - followed: https://eosc-lifesciences-connect.eu/aup-and-uap -> HTTP 200, 3589 chars, title: Home Page
  - policy wording found: Comply, Policy, conditions, responsib
  - *Reviewer action:* Confirm it covers all the node's resources and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **5c** 🟢 PASS — The landing page links to a User Access Policy, and the target was fetched and reads like a policy document.
  - "AUP and UAP" -> https://eosc-lifesciences-connect.eu/aup-and-uap
  - followed: https://eosc-lifesciences-connect.eu/aup-and-uap -> HTTP 200, 3589 chars, title: Home Page
  - policy wording found: Comply, Policy, conditions, responsib
  - *Reviewer action:* Confirm it covers all the node's resources and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **6** 🟢 PASS — A page reached from the landing page identifies a helpdesk or user support route.
  - "CONTACT US" -> https://eosc-lifesciences-connect.eu/contact-information
  - followed: https://eosc-lifesciences-connect.eu/contact-information -> HTTP 200
  - helpdesk wording on that page: help@eosc-lifesciences-connect.eu
  - *Reviewer action:* Confirm the route reaches the node's user support.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en"
  - detected language: en (confidence 1.0)

### EOSC Node Germany
<https://eosc-node.de>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 642 characters of text rendered
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 1 distinct external host(s) linked from the landing page
  - www.nfdi.de (Coordinated by NFDI, Details, NFDI)
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - meta description: "EOSC Node Germany – Coming soon."
  - opening main text: "Scope The German EOSC Node provides seamless access to high-quality FAIR data and specialised services from all science areas, it connects NFDI and other national infrastructures to the EOSC Federation. Intended Users European researchers, connecting to German science organisations and service providers by joining the EOSC Federation through integrated AAI connectivity. Responsible organisation NF..."
  - no organisation-like names matched by pattern
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the name found is this node's own — an approved name was found in the page body, but the list supplied is unscoped, so it does not say which node the name belongs to.
  - EOSC-referencing image asset(s): 2
  - img: EOSC Node Germany
  - inline SVG: Dot grid map of Europe: the EOSC Node Germany in Karlsruhe is connected to the locations of all other EOSC Nodes
  - approved name matched from the unscoped list: "EOSC Node | Germany" (the page writes it "EOSC Node Germany") — the list does not say which name belongs to which node, so this does not establish it is this node's own name
  - *Reviewer action:* Confirm the EOSC logo is visible without scrolling. Confirm the matched name is this node's own; the list supplied does not say.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "EOSC Node Germany" -> https://eosc.eu/building-the-eosc-federation/eosc-node-germany
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 7 outbound link(s) on the landing page
  - main text length: 543 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🔴 **FAIL** — No pointer to an Acceptable Use Policy was found on the landing page. The landing page links to no policies, legal, services or resources page that could carry it. Checklist v3.2 requires it on the NLP, directly or via intermediate pages linked by the NLP, for every Node Exchange resource the page presents, as well as in each resource's EOSC Catalogue metadata; being in the Catalogue alone is not enough.
  - 7 link(s) on the landing page examined, none matching an Acceptable Use Policy
  - note: only 7 links captured, low for a landing page; only 543 characters of main text captured — the DOM was nonetheless complete, so absence stands
  - *Reviewer action:* Confirm on the live page, then ask the node to link an Acceptable Use Policy from the NLP or a page it links to, for each of its resources (one document may cover all of them, and may be the same as the other policy).
- **5c** 🔴 **FAIL** — No pointer to a User Access Policy was found on the landing page. The landing page links to no policies, legal, services or resources page that could carry it. Checklist v3.2 requires it on the NLP, directly or via intermediate pages linked by the NLP, for every Node Exchange resource the page presents, as well as in each resource's EOSC Catalogue metadata; being in the Catalogue alone is not enough.
  - 7 link(s) on the landing page examined, none matching a User Access Policy
  - note: only 7 links captured, low for a landing page; only 543 characters of main text captured — the DOM was nonetheless complete, so absence stands
  - *Reviewer action:* Confirm on the live page, then ask the node to link a User Access Policy from the NLP or a page it links to, for each of its resources (one document may cover all of them, and may be the same as the other policy).
- **6** 🔴 **FAIL** — No contact route of any kind was found among the landing page's links: no mailto:, and no link labelled or addressed as contact, support or helpdesk.
  - 7 link(s) examined
  - note: only 7 links captured, low for a landing page; only 543 characters of main text captured — the DOM was nonetheless complete, so absence stands
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en"
  - detected language: en (confidence 1.0)

### EOSC Node Latvia
<https://eosc.lv/en/>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 7444 characters of text rendered
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 6 distinct external host(s) linked from the landing page
  - cloud.vpc.lv (Demo Nextcloud)
  - dataverse.rsu.lv (RSU Dataverse)
  - dv.dataverse.lv (DataverseLV)
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - meta description: "Digitalization of research activities and participation in the European Open Science Cloud EOSC Node Latvia connects Latvian research data, digital services and research infrastructures with the EOS"
  - opening main text: "EOSC Latvian Node eoscWPmegAdmin 2026-12-11T14:07:09+03:00 Digitalization of research activities and participation in the European Open Science Cloud EOSC Node Latvia connects Latvian research data, digital services and research infrastructures with the EOSC Federation. It serves researchers, research institutions and other research support organisations in Latvia and across Europe, facilitating t..."
  - organisation-like names found: Association; Development Competencies EOSC Competence Centre; Information Technology Shared Service Centre; University
  - about page one level down: https://eosc.lv/en/par-projektu/ (HTTP 200) opening text: "About the project [removed__] 2026-12-11T14:28:28+03:00 Digitalization of research activities and participation in the European Open Science Cloud News Digitalization of Scientific Activity and Participation in the European Open Science Cloud News Project No. ..."
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the name found is this node's own — an approved name was found in the page body, but the list supplied is unscoped, so it does not say which node the name belongs to.
  - EOSC-referencing image asset(s): 6
  - img: EOSC Node Latvia logo.
  - img: EOSC Node Latvia logo.
  - img: Agenda of the online webinar on EOSC EU Node services on 17 December 2026 from 13.00 to 14.30.
  - *Reviewer action:* Confirm the EOSC logo is visible without scrolling. Confirm the matched name is this node's own; the list supplied does not say.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "More on the contribution of Latvia to the EOSC Federation" -> https://eosc.eu/building-the-eosc-federation/eosc-node-latvia
  - "More on the contribution of Latvia to the EOSC Federation" -> https://eosc.eu/building-the-eosc-federation/eosc-node-latvia
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 46 outbound link(s) on the landing page
  - main text length: 6167 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟢 PASS ✎ — reviewer determination of 2026-12-17 (Mario Reale (EOSC-A, Technical Coordination for the EOSC Federation)): The AUP and the UAP are one document, the DataverseLV Terms of Use, which checklist v3.2 allows; it is reached from the landing page through the resource it presents. The tool did not find it because it does not follow links to the node's resources, and the policy is two hops from the landing page, under a Latvian address.
  - The landing page https://eosc.lv/en/ presents the node's resources and links "DataverseLV" to https://dv.dataverse.lv/
  - https://dv.dataverse.lv/ links "Terms of Use" to https://dataverse.lv/lietosanas-noteikumi/
  - https://dataverse.lv/en/lietosanas-noteikumi/ (HTTP 200, in English) is "DataverseLV Terms of Use", covering the rules for using the repository, the rights and obligations of users, and the access conditions and access levels (open, restricted, closed)
  - *The tool's own verdict:* 🔴 **FAIL** — No pointer to an Acceptable Use Policy was found on the landing page. None of the 2 linked page(s) the tool read links to it either, and the landing page links to no other policies, legal, services or resources page. Checklist v3.2 requires it on the NLP, directly or via intermediate pages linked by the NLP, for every Node Exchange resource the page presents, as well as in each resource's EOSC Catalogue metadata; being in the Catalogue alone is not enough.
    - 46 link(s) on the landing page examined, none matching an Acceptable Use Policy
    - 2 linked page(s) read, none linking to an Acceptable Use Policy: https://eosc.lv/en/par-projektu/, https://eosc.lv/en/informativais-pasakums-introduction-to-eosc-eu-node-services/
- **5c** 🟢 PASS ✎ — reviewer determination of 2026-12-17 (Mario Reale (EOSC-A, Technical Coordination for the EOSC Federation)): The AUP and the UAP are one document, the DataverseLV Terms of Use, which checklist v3.2 allows; it is reached from the landing page through the resource it presents. The tool did not find it because it does not follow links to the node's resources, and the policy is two hops from the landing page, under a Latvian address.
  - The landing page https://eosc.lv/en/ presents the node's resources and links "DataverseLV" to https://dv.dataverse.lv/
  - https://dv.dataverse.lv/ links "Terms of Use" to https://dataverse.lv/lietosanas-noteikumi/
  - https://dataverse.lv/en/lietosanas-noteikumi/ (HTTP 200, in English) is "DataverseLV Terms of Use", covering the rules for using the repository, the rights and obligations of users, and the access conditions and access levels (open, restricted, closed)
  - *The tool's own verdict:* 🔴 **FAIL** — No pointer to a User Access Policy was found on the landing page. None of the 2 linked page(s) the tool read links to it either, and the landing page links to no other policies, legal, services or resources page. Checklist v3.2 requires it on the NLP, directly or via intermediate pages linked by the NLP, for every Node Exchange resource the page presents, as well as in each resource's EOSC Catalogue metadata; being in the Catalogue alone is not enough.
    - 46 link(s) on the landing page examined, none matching a User Access Policy
    - 2 linked page(s) read, none linking to a User Access Policy: https://eosc.lv/en/par-projektu/, https://eosc.lv/en/informativais-pasakums-introduction-to-eosc-eu-node-services/
- **6** 🟢 PASS — The landing page links to a route identified as a helpdesk or user support.
  - "support@eosc.lv" -> mailto:support@eosc.lv
  - "support@eosc.lv" -> mailto:support@eosc.lv
  - *Reviewer action:* Confirm the route reaches the node's user support. A helpdesk behind a sign-in form is still a means of contact, but note it.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en-US"
  - detected language: en (confidence 1.0)

### Scholarly Commons
<https://eosc.scholarlycommons.eu/home>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 5266 characters of text rendered
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 4 distinct external host(s) linked from the landing page
  - explore.openaire.eu (Go to EXPLORE →)
  - gotriple.eu (Go to GoTriple →)
  - www.openaire.eu (OpenAIRE)
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - meta description: "Services from trusted providers for the scholarly commons, for institutions, funders, research teams and individual researchers."
  - opening main text: "About Services How to start Use Cases News Training Terms & Policies Join Login About Services How to start Use Cases News Training Terms & Policies Join Login A joint Node of The scholarly communication layer of the EOSC Federation. Contact the Node team The Node About Services How to access Join as a provider EOSC Node profile on eosc.eu All EOSC Nodes EOSC Federation User Forum Terms and polici..."
  - no organisation-like names matched by pattern
  - about page one level down: https://eosc.scholarlycommons.eu/about (HTTP 200) opening text: "About Services How to start Use Cases News Training Terms & Policies Join Login About Services How to start Use Cases News Training Terms & Policies Join Login A joint Node of The scholarly communication layer of the EOSC Federation. Contact the Node team The ..."
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the node name on the page is the official Tripartite-approved one — it was looked for and not found in the page body, which is not proof of absence, since the <title> is not searched.
  - EOSC-referencing image asset(s): 3
  - img: EOSC Node Scholarly Commons
  - img: explore%201.svg
  - img: gotriple.svg
  - *Reviewer action:* Confirm the logo is visible without scrolling, and check the node name against the Tripartite-approved list.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "Node profile on eosc.eu" -> https://eosc.eu/building-the-eosc-federation/eosc-node-scholarly-commons
  - "Node profile on eosc.eu" -> https://eosc.eu/building-the-eosc-federation/eosc-node-scholarly-commons
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 43 outbound link(s) on the landing page
  - main text length: 5266 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟢 PASS — The landing page does not link to an Acceptable Use Policy itself, but a page it links to does. Checklist v3.2 accepts the policy on the NLP or on intermediate pages linked by the NLP. The policy page was fetched too.
  - landing page -> https://eosc.scholarlycommons.eu/contact ("Contact the Node team")
  - via https://eosc.scholarlycommons.eu/contact: "Acceptable Use Policy" -> https://eosc.scholarlycommons.eu/terms-and-policies
  - via https://eosc.scholarlycommons.eu/terms-and-policies: "Terms and Conditions of Service" -> https://www.openaire.eu/terms-of-use
  - *Reviewer action:* Confirm the policy covers every Node Exchange resource the landing page presents, and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **5c** 🟠 review — No pointer to a User Access Policy was found on the NLP, but it links to an Acceptable Use Policy. Checklist v3.2 allows the AUP and the UAP to be provided through the same, single document, so this may satisfy the point.
  - 43 link(s) on the landing page examined, none matching a User Access Policy
  - 4 linked page(s) read, none linking to a User Access Policy: https://eosc.scholarlycommons.eu/contact, https://eosc.scholarlycommons.eu/about, https://eosc.scholarlycommons.eu/terms-and-policies, https://eosc.scholarlycommons.eu/discover
  - an Acceptable Use Policy via https://eosc.scholarlycommons.eu/contact: "Acceptable Use Policy" -> https://eosc.scholarlycommons.eu/terms-and-policies
  - an Acceptable Use Policy via https://eosc.scholarlycommons.eu/terms-and-policies: "Terms and Conditions of Service" -> https://www.openaire.eu/terms-of-use
  - *Reviewer action:* Open the linked an Acceptable Use Policy and confirm it also serves as a User Access Policy for every Node Exchange resource the page presents. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **6** 🟢 PASS — The landing page links to a route identified as a helpdesk or user support.
  - "Helpdesk" -> https://eosc.scholarlycommons.eu/contact
  - *Reviewer action:* Confirm the route reaches the node's user support. A helpdesk behind a sign-in form is still a means of contact, but note it.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en"
  - detected language: en (confidence 1.0)

### METROFOOD-RI
<https://services.metrofood-services.eu/eosc>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 6207 characters of text rendered
  - redirects followed: 3
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 6 distinct external host(s) linked from the landing page
  - catalogues.eosc.metrofood-services.eu (Visit EOSC Catalogues)
  - catalogues.it.metrofood-services.eu (Visit METROFOOD-IT Catalogues)
  - rm.metrofood-services.eu (Visit RM-App)
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - meta description: "Digital services hub of METROFOOD-RI — the European Research Infrastructure for metrology in food and nutrition. Access reference-material databases, service catalogues and node resources."
  - opening main text: "Skip to main content METROFOOD-RI Digital Services Hub Services Contact metrofood.eu ↗ ☰ EOSC Node | METROFOOD-RI Metrology-driven data for safe and sustainable food. Explore our offer View the dedicated Node Page on eosc.eu Our digital ecosystem RM-App Search available reference materials in the agrifood area. Filter by parameter or matrix, or cross-search by matrix–analyte combination. Acceptabl..."
  - organisation-like names found: Casaccia Research Centre; ERIC; Italian National Agency; LifeWatch ERIC; Visit CESSDA LifeWatch ERIC; Visit LifeWatch ERIC
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the name found is this node's own — an approved name was found in the page body, but the list supplied is unscoped, so it does not say which node the name belongs to.
  - EOSC-referencing image asset(s): 3
  - img: EOSC logo
  - img: EOSC Catalogues logo
  - img: EOSC Beyond logo
  - *Reviewer action:* Confirm the EOSC logo is visible without scrolling. Confirm the matched name is this node's own; the list supplied does not say.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "View the dedicated Node Page on eosc.eu" -> https://eosc.eu/building-the-eosc-federation/eosc-node-metrofood-ri
  - "EOSC Node METROFOOD-RI page on eosc.eu" -> https://eosc.eu/building-the-eosc-federation/eosc-node-metrofood-ri
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 34 outbound link(s) on the landing page
  - main text length: 6207 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟢 PASS — The landing page links to what appears to be an Acceptable Use Policy. The link target was not fetched (it is a DOCX document, which the tool does not download or read), so this is a pointer, not a verified document.
  - "Acceptable Use Policy" -> https://services.metrofood-services.eu/METROFOOD-RI_EOSC_Node_AUP_DraftB.docx
  - "Acceptable Use Policy" -> https://services.metrofood-services.eu/METROFOOD-RI_EOSC_Node_AUP_DraftB.docx
  - "Acceptable Use Policy" -> https://services.metrofood-services.eu/METROFOOD-RI_EOSC_Node_AUP_DraftB.docx
  - "Acceptable Use Policy" -> https://services.metrofood-services.eu/METROFOOD-RI_EOSC_Node_AUP_DraftB.docx
  - *Reviewer action:* Open the DOCX and confirm it is an Acceptable Use Policy, in English. No --depth setting will fetch it. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **5c** 🟢 PASS — The landing page links to what appears to be a User Access Policy. The link target was not fetched (it is a DOCX document, which the tool does not download or read), so this is a pointer, not a verified document.
  - "User Access Policy" -> https://services.metrofood-services.eu/METROFOOD-RI_EOSC_Node_UAP_DraftA.docx
  - "User Access Policy" -> https://services.metrofood-services.eu/METROFOOD-RI_EOSC_Node_UAP_DraftA.docx
  - "User Access Policy" -> https://services.metrofood-services.eu/METROFOOD-RI_EOSC_Node_UAP_DraftA.docx
  - "User Access Policy" -> https://services.metrofood-services.eu/METROFOOD-RI_EOSC_Node_UAP_DraftA.docx
  - *Reviewer action:* Open the DOCX and confirm it is a User Access Policy, in English. No --depth setting will fetch it. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **6** 🟢 PASS — The landing page links to a route identified as a helpdesk or user support.
  - "premotec-helpdesk@scc.kit.edu" -> mailto:premotec-helpdesk@scc.kit.edu
  - "Contact us" -> mailto:premotec-helpdesk@scc.kit.edu
  - "premotec-helpdesk@scc.kit.edu" -> mailto:premotec-helpdesk@scc.kit.edu
  - "Contact us" -> mailto:premotec-helpdesk@scc.kit.edu
  - *Reviewer action:* Confirm the route reaches the node's user support. A helpdesk behind a sign-in form is still a means of contact, but note it.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en"
  - detected language: en (confidence 1.0)

### ENVRI
<https://envri-hub.envri.eu/pages/envri-node-entry-point/>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 4556 characters of text rendered
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 7 distinct external host(s) linked from the landing page
  - catalogue.envri.eu (Catalog of Services, Catalogue of Services)
  - chat.envri.eu (AI Environmental Expert, AI Expert)
  - datacatalog.envri.eu (Catalogue of Data)
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - meta description: "ENVRI HUB"
  - opening main text: "ENVRI Hub Policies I consent to the Terms and Conditions Here you will find the conditions under which you use the ENVRI Hub. This includes acceptable use and liability disclaimer. If you do not consent to such use of the Hub, further access is denied. I understand and acknowledge the Privacy Policy The Privacy policy explains how the ENVRI Hub manages and protects personal data, particularly in t..."
  - organisation-like names found: ACTRIS ERIC; EOSC Association
  - about page one level down: https://envri-hub.envri.eu/pages/about/ (HTTP 200) opening text: "ENVRI Hub Policies I consent to the Terms and Conditions Here you will find the conditions under which you use the ENVRI Hub. This includes acceptable use and liability disclaimer. If you do not consent to such use of the Hub, further access is denied. I under..."
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the name found is this node's own — an approved name was found in the page body, but the list supplied is unscoped, so it does not say which node the name belongs to.
  - EOSC-referencing image asset(s): 2
  - img: Page Banner
  - img: EOSC Node Logo
  - approved name matched from the unscoped list: "EOSC Node | ENVRI" — the list does not say which name belongs to which node, so this does not establish it is this node's own name
  - *Reviewer action:* Confirm the EOSC logo is visible without scrolling. Confirm the matched name is this node's own; the list supplied does not say.
- **4** 🟢 PASS — Links to a specific node entry under eosc.eu/building-the-eosc-federation.
  - "EOSC Node | ENVRI profile" -> https://eosc.eu/building-the-eosc-federation/eosc-node-envri
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 36 outbound link(s) on the landing page
  - main text length: 3713 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟢 PASS — The landing page links to an Acceptable Use Policy, and the target was fetched and reads like a policy document.
  - "User Access Policy and the Acceptable Use Policy" -> https://envri-hub.envri.eu/pages/envri-node-entry-point/user-access-policy-and-the-acceptable-use-policy/
  - followed: https://envri-hub.envri.eu/pages/envri-node-entry-point/user-access-policy-and-the-acceptable-use-policy/ -> HTTP 200, 965 chars, title: ENVRI Hub
  - policy wording found: Conditions, Policy, Terms, permitted
  - *Reviewer action:* Confirm it covers all the node's resources and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **5c** 🟢 PASS — The landing page links to a User Access Policy, and the target was fetched and reads like a policy document.
  - "User Access Policy and the Acceptable Use Policy" -> https://envri-hub.envri.eu/pages/envri-node-entry-point/user-access-policy-and-the-acceptable-use-policy/
  - followed: https://envri-hub.envri.eu/pages/envri-node-entry-point/user-access-policy-and-the-acceptable-use-policy/ -> HTTP 200, 965 chars, title: ENVRI Hub
  - policy wording found: Conditions, Policy, Terms, permitted
  - *Reviewer action:* Confirm it covers all the node's resources and is in English. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **6** 🟢 PASS — The landing page links to a route identified as a helpdesk or user support.
  - "Help Desk" -> https://helpdesk.envri.eu/
  - *Reviewer action:* Confirm the route reaches the node's user support. A helpdesk behind a sign-in form is still a means of contact, but note it.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en"
  - detected language: en (confidence 1.0)

### EOSC Node Switzerland
<https://eosc.ch/>

- **1** 🟢 PASS — Served content to an anonymous request, satisfying branch (a).
  - HTTP 200 anonymously, 1233 characters of text rendered
- **1R** 🟠 review — Not assessable in full: it quantifies over every Node Exchange resource reachable through the landing page, including through intermediate pages, and whether a given login is genuinely EOSC AAI compliant is settled under requirement [P.2] of the Production 1.0 Checklist rather than by reading HTML. One level of crawling narrows this but cannot close it.
  - 0 distinct external host(s) linked from the landing page
  - depth 1: 8 of 8 followed page(s) were served anonymously, so those are publicly accessible
  - *Reviewer action:* Walk the external hosts above; for each resource, confirm it is either anonymous or behind EOSC AAI.
- **2** 🟠 review — Requires reading the page: "clearly state" is a judgement about whether the prose conveys scope, intended users, and the responsible organisation to a researcher. Evidence is extracted below so the decision is quick.
  - opening main text: "Welcome to EOSC Node Switzerland EOSC Node Switzerland is your gateway to Swiss research data, services and infrastructures. The node connects researchers at Swiss institutions with resources across the EOSC Federation, and makes Swiss resources available to researchers across Europe. EOSC Node Switzerland (EOSC-CH) is part of the EOSC Federation and is coordinated by ETH Zurich, with SERI, the SN..."
  - organisation-like names found: Node Switzerland EOSC Federation Consortium
  - about page one level down: https://eosc.ch/about/ (HTTP 200) opening text: "EOSC Node Switzerland Connecting Swiss research to the European Open Science Cloud. EOSC-CH is Switzerland’s national entry point to the EOSC Federation. It connects Swiss data, services and infrastructures to Europe – and European resources to Swiss researche..."
  - *Reviewer action:* Read the extracted text and confirm all three elements are present and clear.
- **3** 🟠 review — An EOSC-referencing image asset is present, so the logo requirement is likely met. Two things remain human judgements: whether it is "clearly and visibly" shown, and whether the name found is this node's own — an approved name was found in the page body, but the list supplied is unscoped, so it does not say which node the name belongs to.
  - EOSC-referencing image asset(s): 2
  - img: EOSC Node Switzerland
  - img: EOSC Node Switzerland
  - approved name matched from the unscoped list: "EOSC Node | Switzerland" (the page writes it "EOSC Node Switzerland") — the list does not say which name belongs to which node, so this does not establish it is this node's own name
  - *Reviewer action:* Confirm the EOSC logo is visible without scrolling. Confirm the matched name is this node's own; the list supplied does not say.
- **4** 🔴 **FAIL** — No link to eosc.eu was found on the landing page.
  - 18 link(s) examined, none pointing to eosc.eu
  - the node's dedicated page exists at https://eosc.eu/building-the-eosc-federation/eosc-node-switzerland/ but is not linked from here
  - note: only 18 links captured, low for a landing page — the DOM was nonetheless complete, so absence stands
- **5a** 🟠 review — Quantifies over "all Node Exchange research resources offered by the Node", which cannot be enumerated from the landing page alone. Since checklist v3.2 each resource's purpose description must be on the NLP that presents it (directly or on a page the NLP links to) and in the resource's metadata in the EOSC Catalogue; the tool reads neither the resource list nor the Catalogue.
  - 18 outbound link(s) on the landing page
  - main text length: 1006 characters
  - *Reviewer action:* List the node's Node Exchange resources, then confirm each has an English purpose description on the NLP (or a page it links to) and in its EOSC Catalogue metadata.
- **5b** 🟠 review — No pointer to an Acceptable Use Policy was found on the NLP, but it links to a User Access Policy. Checklist v3.2 allows the AUP and the UAP to be provided through the same, single document, so this may satisfy the point.
  - 18 link(s) on the landing page examined, none matching an Acceptable Use Policy
  - 8 linked page(s) read, none linking to an Acceptable Use Policy: https://eosc.ch/user-access-policy/, https://eosc.ch/contact/, https://eosc.ch/about/, https://eosc.ch/about/eosc-federation/, https://eosc.ch/resource-catalogue/ ...
  - a User Access Policy: "User access policy" -> https://eosc.ch/user-access-policy/
  - a User Access Policy via https://eosc.ch/user-access-policy/: "User access policy – EOSC-CH" -> https://eosc.ch/user-access-policy/
  - *Reviewer action:* Open the linked a User Access Policy and confirm it also serves as an Acceptable Use Policy for every Node Exchange resource the page presents. Checklist v3.2 also requires it in each resource's metadata in the EOSC Catalogue, which this tool does not read.
- **5c** 🟠 review — The link target was fetched but does not read like a User Access Policy: 47 characters of main text and little substance. It may be a landing stub that points further on.
  - followed: https://eosc.ch/user-access-policy/ -> HTTP 200
  - title: User access policy – EOSC-CH
  - *Reviewer action:* Open the target and find where a User Access Policy is actually published.
- **6** 🟠 review — A contact page exists and offers a way to get in touch, but nothing on it identifies a helpdesk specifically. The checklist asks for the node helpdesk, and general enquiries may not satisfy that.
  - "Contact" -> https://eosc.ch/contact/
  - followed: https://eosc.ch/contact/ -> HTTP 200
  - address given: mailto:eosc@sl.ethz.ch
  - *Reviewer action:* Confirm whether any route reaches the node's user support, not a general mailbox or an unrelated service.
- **7** 🟢 PASS — The main content is English and the page declares English.
  - declared lang attribute: "en-GB"
  - detected language: en (confidence 1.0)
