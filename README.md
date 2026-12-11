# ECB Community of Interest: GitHub Pages package

This package contains the complete static files from the existing published website (version 1). It preserves the site's visible wording, design, illustrations, stylesheet, and JavaScript. The only changes to existing files are HTML references that move the original assets into `css/`, `js/`, and `images/`.

Unzip the package first. Upload the extracted contents, with `index.html` at the publishing root. Do not upload the ZIP as the website, and do not place the extracted files inside an extra folder in your publishing root.

## Complete file inventory

| File | Purpose |
| --- | --- |
| `index.html` | Home |
| `about.html` | About Us |
| `resources.html` | Resources & Networks |
| `events.html` | Events & Insights |
| `involved.html` | Get Involved, participation, and resource suggestions |
| `toolkits.html` | Toolkits & Guides, including browser-based filters |
| `literature.html` | Academic Literature, including browser-based filters |
| `networks.html` | Networks & Centres |
| `css/style.css` | Complete original styles, including responsive layouts |
| `js/app.js` | Mobile menu and collection filters |
| `images/mark.svg` | Original brand mark |
| `images/blocks.svg` | Homepage illustration |
| `images/resources.svg` | Interior-page illustration |
| `.nojekyll` | Empty file that disables Jekyll processing for this static package |
| `README.md` | These publishing instructions and content review notes |
| `validation.txt` | Checks performed and verification limits |
| `checksums.sha256` | SHA-256 checksums of every other packaged file |

The last three files are supporting documentation. They are not linked from the website and can be retained in the repository. No ChatGPT hosting configuration, credentials, or Git history is included. No installation, compilation, source generator, or development server is needed to publish these ready-made files.

## Publish on GitHub Pages

1. Create or select the GitHub repository that will hold the website.
2. Upload the extracted files and folders to the `main` branch, keeping the folder structure intact. Confirm that `index.html`, `css/`, `js/`, and `images/` are at the repository root.
3. Include the empty `.nojekyll` file. If your computer hides dotfiles, show hidden files before uploading, or create a file named `.nojekyll` directly in GitHub with no content.
4. Open the repository's **Settings > Pages**.
5. Under **Build and deployment**, choose **Deploy from a branch**, select **main** and **/(root)**, and save.
6. Wait for GitHub's deployment to finish, then use **Visit site** in the Pages settings.
7. Check the homepage, all navigation links, the collections' filter buttons, and the mobile menu on a phone. Confirm that all three illustrations display correctly.

All site references are relative. They support both a GitHub project URL containing a repository subdirectory and a custom domain. Keep the filenames lowercase and retain the `.html` extensions in links.

This package does not include the original ChatGPT Sites access gate. A standard GitHub Pages publication is public, even when its repository is private. The original private ChatGPT site is not changed by this export.

## Add your custom domain later

No `CNAME` file is included because you requested instructions for adding the domain later.

1. Register the domain in an account you control.
2. Follow GitHub's domain-verification instructions if you want to verify ownership before attaching it.
3. In your repository, open **Settings > Pages > Custom domain**. Enter the exact hostname you intend to use and save. Enter only the hostname, without `https://` or a path.
4. With the branch-based publishing setup above, GitHub creates a `CNAME` file in your publishing root. If you create it yourself instead, name it exactly `CNAME` (uppercase, no extension) and put your actual hostname on its own line. Do not leave an example hostname in that file.
5. After adding the domain in GitHub, configure its DNS records at your domain provider. For a `www` subdomain, the DNS CNAME target is your GitHub account's or organization's `USERNAME.github.io` hostname, without a repository name. For a root domain, follow GitHub's current A/ALIAS/ANAME instructions in the official guide linked below.
6. Wait for GitHub's DNS check and HTTPS certificate to finish, then enable **Enforce HTTPS** when available.
7. Keep the real `CNAME` file when you upload later site revisions. No HTML path changes are needed when switching to the custom domain.

The repository's `CNAME` file and your provider's DNS CNAME record are separate configuration steps. You do not need to buy separate website hosting to use GitHub Pages.

Official GitHub instructions:

- [Create a GitHub Pages site](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)
- [Manage a custom domain](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)

## Static compatibility and functionality

The site uses plain HTML, CSS, JavaScript, and SVG images. It has no React or other framework dependency, database, server-side code, API request, login implementation, or working contact form. Its filters and mobile menu run entirely in the visitor's browser. The supplied files need no site build step; GitHub handles deployment.

Participation and suggestion buttons currently link to explanatory text on `involved.html`. They do not register members or submit suggestions. The contact link also goes to that page and does not send email. If you later want a contact method while keeping the site static, the simplest option is a `mailto:` link using a confirmed community email address. A link to an externally hosted signup or submission form is another option. Neither has been added because you requested no wording or design changes and supplied no contact destination.

## Image inventory

| Exact path | Used on | Included? |
| --- | --- | --- |
| `images/mark.svg` | Header on all eight pages | Yes |
| `images/blocks.svg` | Homepage hero in `index.html` | Yes |
| `images/resources.svg` | Hero on all seven interior pages | Yes |

No images need to be supplied by you. Small icons are embedded SVG markup within the HTML and are already included. There are no external image URLs, web fonts, CDN scripts, or separately downloaded icon packages.

The exact original `blocks.svg` is complete, passes XML validation, and rendered in a separate local SVG rasterization check. It did not render in the managed browser preview, where opening the image directly reported an XML "Unexpected end of stream" error. The cause was not established. The original SVG has been preserved without edits; check its display by opening the extracted homepage locally and again after the GitHub upload. Browser rendering of this illustration remains unverified for the final host.

## Existing draft content to review before launch

The files are technically organized for publication. The following unfinished content already exists in the site and is deliberately preserved.

| Page | Existing content that needs a decision or completion |
| --- | --- |
| `about.html` | Co-chair names, biographies, and governance details await review. |
| `toolkits.html` | All six listed entries are explicitly labelled draft topic placeholders. Authors/publishers and original resource links are missing. |
| `literature.html` | All five listed entries are explicitly labelled draft topic placeholders. Authors, years, sources, and DOIs are missing. |
| `networks.html` | All three directory sections lack verified organizations and original links. |
| `events.html` | No confirmed events are listed. Webinars, community meetups, and speaker series are possible activity formats; dates, speakers, and registration are unconfirmed. Insights & Updates has no published items. |
| `involved.html` | Membership and contact arrangements are unfinished; registration is not open. No suggestion-submission channel is supplied. French content is promised for a later language review but is not included. |
| `resources.html` | Its cards lead to the draft collections and empty directory sections described above. Presentations & Case Examples leads to the empty Insights & Updates section. |
| `index.html` | Its events, resources, insights, and participation cards lead to those same unfinished sections. |

Exact toolkit topic placeholders:

- Evaluation capacity self-assessment
- Planning for evaluation use
- Building evaluative thinking
- Organizational learning
- Evaluation planning
- Community evaluation resources

Exact literature topic placeholders:

- Evaluation capacity in organizations
- Evidence use in public policy
- Evaluative thinking in practice
- Organizational learning and evaluation
- Evaluation in policy and practice

The directory sections awaiting entries are Networks, Research & Innovation Centres, and Communities of Practice. There are no missing HTML destinations or missing fragment anchors in the package; these are content gaps rather than broken navigation.

## Titles, descriptions, and mobile support

Each page retains its existing page-specific title, UTF-8 declaration, short meta description, English language declaration, and mobile viewport tag. The original short meta description is shared across the eight pages. The original responsive CSS and mobile menu code are included unchanged.

## Later updates

Edit the HTML file for the page you want to change, or the shared CSS/JavaScript file for a site-wide change, and upload the revised files to the same publishing branch. Keep the folder structure and your real `CNAME` file. You can return to this conversation for help preparing revised files. Updates made to the original ChatGPT-hosted site do not automatically update this GitHub copy.
