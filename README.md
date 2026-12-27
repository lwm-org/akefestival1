# Aké Arts & Book Festival: website content

This repository holds every word, price, date and picture on the Aké Arts & Book Festival website (Aké Lagos and Aké London). It holds no code that draws pages. The website is built from these files, so a change here is a change on the site after the next build.

You can change things in two ways:

- **In the content manager** at `/admin/` on the website (Sveltia CMS). Sign in with your GitHub account, pick a section on the left, edit, and press Publish. This is the normal way.
- **By editing the files** directly on GitHub and opening a pull request. Useful for bulk changes.

## Where things live

| Folder | What it holds |
| :---- | :---- |
| `data/site.json` | Site name, Google description, welcome screen, top bar, footer, newsletter box, small labels used everywhere, the page-not-found text |
| `data/nav.json` | The menus (Lagos pages, London pages), the Festivals panel, the London sub-menu, the phone menu card and bottom bar |
| `data/shops.json` | The two shops (Lagos in naira, London in pounds), shop filters and sorting |
| `editions/` | One file per festival year, 2013 to 2026, plus Aké London 2027 and the Aké Lagos 2027 stub |
| `strands/` | The eight What's On strands |
| `sessions/` | Programme sessions, Lagos 2026 and the London day |
| `guests/` | Festival guests |
| `books/` | Festival books shown on the home page |
| `review_issues/` | Every issue of Aké Review |
| `recordings/` | Watch on demand, one file per year; `_channel.json` holds the YouTube channel link |
| `posts/` | News stories and guest interviews (Markdown) |
| `press/` | Press kit: releases, logos, photos, TV reports |
| `gallery/` | Photo albums, one per year |
| `partners/`, `team/`, `venues/`, `tickets/` | As named |
| `products/`, `delivery_options/` | The shop |
| `faqs/` | Questions and answers (London page, press) |
| `pages/` | One file per page of the site: its top section and the sections below it, in order |
| `forms/` | Form fields, the messages under each form, error messages and the pop-up after sending |
| `emails/` | Every email the site sends |
| `public/images/` | Pictures, served at `/images/...`; `public/files/` holds downloads; `public/favicon.ico`, `icon.png` and `apple-touch-icon.png` are the site icons |
| `parked-needs-decision/` | Pictures waiting for a decision; no site reads them |
| `admin/config.yml` | The content manager's setup |
| `CHECKLIST.md` | Everything still to fill in |

Text in `{curly brackets}` is filled in automatically by the site (a name, a date, an order number). Keep the brackets and edit the words around them. Placeholders such as `£[price]` or "to be confirmed" are left exactly as they are until you have the real detail; `CHECKLIST.md` lists them all.

House rule: no long dashes (em-dashes) anywhere. Use a comma, a colon, a full stop or a short dash with spaces ( - ). The check below refuses them.

## How to change...

**A word or sentence.** Find the page in **Pages** (each page shows its web address, for example `/lagos/venue`). Words at the top of the page are under *Top of the page*; everything below is under *Sections*, in the order the page shows them. Words used on every page (menu, footer, small labels) are in **Site settings**. Edit and Publish.

**A picture.** Open the entry (a festival, a review issue, a product, a guest), click the picture field, upload. Pictures land in `public/images/`. Where no picture exists yet, the field shows a caption: the site prints that caption in an empty frame until a picture is added. Keep the caption as a short description of the picture; it is also what screen readers read.

**A news story.** **News stories** > New Story. Fill in Title, Date (YYYY-MM-DD), City (lagos, london or shared), Summary, Text, and for press coverage the Outlet, Written by and Link to the original. Set Status to *published*.

**A product.** **Shop products** > New Product. Prices are in the smallest unit: kobo for naira (₦10,000 is `1000000`), pence for pounds (£12 is `1200`). Leave the pound price empty until it is set. Choose which shops sell it.

**A session.** **Programme sessions** > New Session. Fill in Festival year, City, Strand, Day (as shown, e.g. `Sat 21 Nov`), Start time (`14:20`), People (each with a role: Author, Panellist, Performer, Host). Paste the YouTube link into *Recording link* once the recording is up.

**A guest, a book, a festival year:** the same pattern, in **Guests**, **Festival books** and **Festivals**.

## For developers

- The contract is `CONTENT-SCHEMA.md` in the site kit. Every design reads the same files.
- To add a field: change the schema first, then add the field to the files (with a value or an empty one on every entry), then declare it in `admin/config.yml` so editors see it and the content manager keeps it when it saves, then add it to `REQUIRED` in `scripts/validate.py` if every entry must carry it.
- Fields this repository carries beyond the schema's list, all declared in `admin/config.yml`:
  - every collection: `order` where entries have a set order;
  - `books`: `book_chat` (the book chat's name as printed), `recording_url` (the book chat on YouTube);
  - `review_issues`: `also` (the "Also in this issue" lines), `buy_url` (the issue on Ouida Books);
  - `recordings`: `items`, each `{title, url, event_type, thumbnail}`; `event_type` is one of Bookchats, Panel discussions, Conversations, Film, Poetry, Music, Bookstore, Marketplace, Eat the Book, School visits, Volunteers, Interviews; an empty `thumbnail` means YouTube's own;
  - `gallery.photos[]`: `credit`, `credit_url`, `event_type` (same labels as recordings);
  - `team`: `photo` (a picture slot);
  - `venues`: `photo` (main picture slot) and `photos` (a list of picture slots with `credit_url` for licensed photos); `venues.hotels[]`: `photo`;
  - `partners`: `logo_ink` (the one-colour logo);
  - `press`: `photos` (picture slots) and `files` (`{label, url}` downloads);
  - `posts`: `kind` (story or interview), `date_display`, `outlet`, `byline`, `source_url`, `also_in` (other outlets that ran the piece, `{outlet, source_url}`), `recording_url`, `quote`, `status` (published or placeholder), `inline_image` (a picture slot inside the text), and for interviews `guest`, `guest_description`, `interviewer`, `year`, `length_minutes`;
  - `partners`: `tier` (partner, sponsor or supporter, empty when not placed), one tier for every city in the entry's `city`; `kind` still says what the organisation is (organiser, venue and so on);
  - `venues.hotels[]`: `address`, `email`, `rooms`, `walk_minutes`, `walk_distance` (as the venue states it, e.g. "400 m"), `whatsapp` (a wa.me link) and `whatsapp_display` (the number as printed);
  - `tickets`: `price_minor` and `currency` (see Money below), `takes_add_ons` (an add-on can be added to this ticket), `add_on` (this ticket is itself an add-on), `highlight` (the ticket to draw attention to);
  - `data/site.json`: `brand` (the official logos, logos for dark grounds, share pictures and icons) and `launch.london_programme` (false hides `/london/programme` until launch);
  - `editions/2027-lagos.json`: a stub, because the dump names Aké Lagos 2027 with dates to be announced.
- Picture slots everywhere have one shape: `{image, caption, credit}`. An empty `image` means the design draws the caption in an empty frame.
- Money is integer minor units plus a currency code. `null` means not set yet, never zero.
- Page sections (`blocks`) use six types: `text`, `cards`, `cta`, `form`, `picture_slot`, `table`. A block with `source` draws its entries from a collection (for example `source: guests` with `filter: {edition_year: 2026}`) or from another file (`pages/lagos.md#register`, `data/site.json#footer.social`); its own `items` are for fixed cards written on the page.
- Run the check before every commit: `python3 scripts/validate.py` (standard library only). It parses every JSON file, checks required fields per collection, refuses em-dashes and checks that every `/images/...` reference exists under `public/`.
