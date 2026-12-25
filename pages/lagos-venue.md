---
route: /lagos/venue
title: Venue and where to stay
tab_title: Venue · Aké Lagos
description: ''
city: lagos
side_menu: []
hero:
  kicker: Attending Aké
  title: Venue and where to stay
  lead: The 2026 festival venue, and the hotels a short walk away.
  buttons: []
blocks:
- type: text
  id: welcome
  kicker: ''
  title: ''
  body: ''
  source: venues/lagos-silkwood-2026.json#travel
- type: cards
  id: facts
  kicker: ''
  title: ''
  lead: ''
  variant: facts
  source: ''
  filter: {}
  items:
  - title: from Murtala Muhammed International Airport
    body: '{minutes}'
  - title: safe, with places to eat, drink and stay
    body: Ikeja GRA
  - title: within a short walk or ride
    body: '{number} hotels'
  buttons: []
- type: cta
  id: venue
  kicker: The venue · 19–21 November 2026
  title: Silkwood Hotel Ikeja, 261 Sobo Arobiodu Street, Ikeja GRA, Lagos
  body: ''
  buttons:
  - label: Open in maps
    href: ''
    status: live
  - label: Get directions
    href: ''
    status: live
  venue_ref: lagos-silkwood-2026
- type: cta
  id: accommodation
  kicker: Accommodation
  title: Need a hand?
  body: For enquiries, or if you need a hand with securing accommodation, please send an email to the logistics team. We’re happy to help.
  buttons:
  - label: Write to office@akefestival.org
    href: mailto:office@akefestival.org
    status: live
- type: cards
  id: hotels
  kicker: ''
  title: Where to stay
  lead: ''
  variant: ''
  source: venues/lagos-silkwood-2026.json#hotels
  filter: {}
  items: []
  buttons: []
  search:
    label: Search hotels
    placeholder: Search hotels or streets…
    distance_label: Distance from the venue
    distance_options:
    - All
    - Under 10 minutes
    - Short ride
    empty: No hotels match. Try another search or filter.
  card_buttons:
  - Website
  - Email
  - WhatsApp
  - '{n} min walk'
  note: Rooms and rates are on each hotel’s own website, or ask the hotel directly.
---
