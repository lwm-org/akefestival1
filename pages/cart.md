---
route: /cart
title: Your cart
tab_title: Your cart
description: ''
city: shared
side_menu: []
hero:
  kicker: Shop › Cart
  title: Your cart
  lead: ''
  buttons:
  - label: Keep shopping
    href: /shop
    status: live
  - label: Empty the cart
    href: ''
    status: live
blocks:
- type: cta
  id: empty
  kicker: ''
  title: Your cart is empty
  body: Tees, mugs, bottles, key holders and every issue of Aké Review are waiting in the shop.
  buttons:
  - label: Go to the shop
    href: /shop
    status: live
  - label: Aké Review
    href: /review
    status: live
- type: text
  id: delivery-line
  kicker: ''
  title: ''
  body: '{price} in Lagos State · {price} elsewhere in Nigeria · Free · from {amount}'
  source: delivery_options
- type: form
  id: checkout
  form_ref: checkout
  kicker: Your details
  title: Checkout
  lead: ''
  delivery_choices:
    lagos:
    - Deliver to my address
    - Collect at Aké Lagos
    london:
    - Deliver to a UK address
    - Collect at Aké London
  london_note: We deliver to UK addresses only. Sending to Nigeria? Switch to Shop Aké Lagos
- type: table
  id: summary
  kicker: ''
  title: Order summary
  lead: ''
  columns:
  - Line
  - Value
  rows:
  - - Subtotal
    - ''
  - - Delivery
    - Free / Choose your state
  - - Total
    - ''
- type: cta
  id: pay
  kicker: ''
  title: ''
  body: ''
  buttons:
  - label: Pay {total}
    href: ''
    status: live
  - label: Continue to payment
    href: ''
    status: live
  working:
  - Checking your details…
  - Opening secure payment…
  notes_ref: data/shops.json#shops.pay_note
---
