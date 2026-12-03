# DIC Tools & Resources — rules for any AI editing this site (ChatGPT, Claude, others)

Owner: Stephen Alvarado, DIC Manager. Make only the changes he asks for, and show a preview before anything goes live.

## Always
1. Start from the latest version of `index.html` on `main`. Never paste in an older copy. Older copies undo approved work.
2. Change only what was asked. Keep everything listed below as is.
3. Check every change on computer and phone before saving.
4. Preview first at `preview/index.html` (served at /dic-tools/preview/). Update the live `index.html` only after the owner approves.
5. Keep the preview up to date at all times. Every change goes into `preview/index.html` first. After publishing, `preview/index.html` must match `index.html` exactly (only the noindex tag differs). Never change `index.html` without the same change in the preview.

## Locked: do not undo
- **No Claude or ChatGPT pages.** Every button opens a page on this GitHub site (or a Google page). Never link to claude.ai or chatgpt.com.
- **One page per tool.** booking/, classroom/, schedule/, calculator/, pricechart/, consumables/, dashboard/, downloads/ each have a small index.html that loads the main index.html. Old "#name" links forward to these pages. Edit only the main index.html.
- **Prices.** The Price Chart is the master price list. The Calculator reads its prices from the Price Chart (`dicPrices()`). Never type prices into the Calculator.
  - Bond: "Universal Bond (36″ roll)", $0.66 / linear ft.
  - Plotter heading: "36″ & 44″ rolls".
- **Staff tools.** Consumables and the Workshop Dashboard always ask for the admin password, every time. This applies from home page cards, menus, direct links and the back button.
  - Each card shows the small 12px lock icon in its lower-right corner.
  - In every dotted menu, Consumables and Workshop Dashboard show the same 12px lock icon on the right side of the row.
  - Workshop Dashboard: the correct password opens the black-and-white Workshop Dashboard design on the same page (no new tab, no Google page). Never swap in the older Google dashboard design.
  - Dashboard numbers are live: the DIC Consumables Helper copies the booking script's dashboard feed weekdays at 8 AM, 12 PM, 3 PM and 6 PM (refreshDashboard triggers). The page asks the helper for them after the password. Never edit the booking script; only read it.
  - Consumables: the correct password opens Consumables on the same page. Counts save to the "DIC Consumables" Google Sheet through its helper script (tools/consumables_helper.gs). Each number saves about a second after typing stops (and when the page is closed). Save PDF downloads the PDF for staff and emails Stephen a copy (subject "Consumables Report Saved"); staff see "Copy sent to Stephen" or a warning if it failed. Timer Alert checks at 5 PM and 11 PM.
  - Never show a "Private DIC tool" page.
- **Menu.** Every page shows the same dotted menu (Home, Workshops & Classes, Print Studio, Staff, DIC Downloads). The script `menu-here` marks the page you are on with "You're already here" (Home on the landing page only). Do not remove it. The dotted menu is the main navigation: never add back links such as "← All DIC tools" or "Back to DIC Tools" on any page.
- **Back-to-top arrow (phone only, locked).** Script `top-arrow`: a small 40px black circle with a white arrow, bottom right, just above the pinned footer. It appears only when you reach the bottom of a page and never covers content. Never shown on computer.
- **Footer.** The footer is pinned to the bottom of the screen on every page, on computer and phone.
  - The credit line is small and light gray.
- **Home page.** 4 aligned columns: Workshops & Classes (Workshop Booking, Classroom Lookup), Print Studio (Calculator, Price Chart), Staff (Student Workers, Consumables, Workshop Dashboard), DIC Downloads.
  - 2 columns on tablet, 1 on phone.
- **Student Worker Schedule.** Reads the Student Workers Google Calendar live through the DIC helper script. Do not type in shifts by hand.
  - First names only. Never show last names.
  - Department: DIC.
  - Locations: 5th Floor (Reception Office) and 1st Floor (Print Studio).
  - Current Day is the default view.
  - Week at a Glance is split by floor: a "5th Floor · Reception Office" section, then a "1st Floor · Print Studio" section, each with its own day cards and a one-line "Possible gaps" note underneath.
  - **Week at a Glance design is locked.** Do not change its spacing, floor subheadings, day cards, gap between the two floors, or the "Possible gaps" lines (computer and phone).
  - Current Day uses the same floor subheadings, spacing, floor separation and one "Possible gaps" line under each floor as Week at a Glance, with the large name cards.
- **DIC Downloads.** Each PDF row has a View PDF button (opens in a new tab) and a Download PDF button (saves a copy); both must work on computer and phone. PDFs live in docs/ and are public. Add a new file as one new row. Sections: Tour Guides, Print Support, DIC Studio. Downloadable PDFs never include the "Created and managed by" credit line. One source: every Downloads PDF is built from docs/src/ (tour-guides.html, copier-registration.html, dic-studio-guide.html). Edit only there, run `node tools/build-downloads.js`, then publish. GitHub also rebuilds the PDFs by itself whenever docs/src/ changes (.github/workflows/build-downloads.yml). The DIC Studio Guide QR code opens the DIC Bookings page; the 509A booking card links to the guide PDF. Never edit a PDF by hand or keep a second copy.
- **Design.** Black-and-white DIC style. Fields line up on computer and phone.
- **Accessibility (ADA / WCAG 2.0 AA, SVA VAP memo, locked).** Style `a11y` and script `a11y-js` (in the main page and every embedded tool page): "Accessibility" link in the black footer and an "Accessibility help" button as the first Tab stop (top center, only on keyboard focus), both opening the accessibility notice (dic@sva.edu, 212.592.2000 ext. 2150, 5th floor, 209 East 23rd Street); pages marked lang="en"; page titles announced as the main heading; hidden home cards are skipped by the keyboard on tool pages; visible focus ring on every input. Text must meet 4.5:1 contrast: no light gray text (use #6f6f6f or darker; credit line #6b6b6b). The Consumables Save PDF carries an invisible text layer. Check every change with an accessibility test before publishing.
- **Site colors (approved Dec 2026).** SVA seal deep red (#AC2411). Small count circles black fill, white number (style `count-circles`). Big card numbers black. Card rollover (home cards and booking cards) pale red (#F3DEDB). Background white. Bars, buttons, menu dots and footer stay black/white/gray. Change colors only when the owner approves picks from his Claude test panel; never add the color picker to this site.
- **Page column (locked, computer).** Every page uses the same column: fills the screen with 48px sides, max 1440px wide (1440px in every .wrap/.v/.foot/footer rule). Left line: logo, intro line and first card/section start on the same edge. Right line: menu dots (style `dots-edge`), card rows, tables and boxes end on the same edge. Booking cards fit this column. Phone unchanged.
- **Calculator layout is locked.** Computer: every input box lines up top and bottom with its price box. Phone: each row is one line (B/W, Color, 2-sided, price; or Length/Cuts, price) with even 10px gaps; the length note sits under its box without touching the line below.
- **Logo.** Site page headers use the SVA seal in the approved site color (now deep red #AC2411) (80px on computer and tablet, 68px on phone left of the title; one turn (4s) when the page opens, then spins again on hover/tap and turns with scrolling (script `a11y-js`); never a nonstop spin (ADA: motion over 5s needs a way to stop); still for reduced-motion). On every page except the landing page, clicking or tapping the seal (or Enter on it) goes back to the home page (script `a11y-js`). On phone, titles use clamp(24px,7.4vw,34px) so they never touch the menu dots; the script `seal-center` keeps the phone seal centered on the title and "Digital Imaging Center" text (runs on load/resize only, no observers). Downloads PDFs and the Consumables Save PDF use the blue SVA NYC mark at 50px tall. Downloads PDFs keep a 1/4 inch print-safe border and blue numbered step circles.
- **Page header is locked to the landing page.** Logo, divider, title line, "Digital Imaging Center" and menu dots sit in exactly the same spot on every page (computer and phone). Every title uses the same type size as "DIC TOOLS & RESOURCES"; only the words change. Short titles: Workshop Booking, Classroom Lookup, Student Workers, DIC Calculator, DIC Price Chart, Workshop Dashboard, Consumables Report, DIC Downloads. The script `title-lock` keeps the title height fixed and ends the title line where the title text ends; do not remove it. It must run once per load, resize or title change only (it skips its own edits); never let it re-trigger itself, or Safari on iPhone freezes.
