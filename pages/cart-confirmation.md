---
route: /cart/confirmation
title: Your order
tab_title: Your order
description: ''
city: shared
side_menu: []
hero:
  kicker: ''
  title: Checking your payment…
  lead: This takes a second.
  buttons: []
blocks:
- type: cta
  id: paid
  kicker: Paid
  title: Thank you, {name}. Your order is paid.
  body: Order {number}. We’ve emailed your receipt to {email}.
  buttons:
  - label: Back to the shop
    href: /shop
    status: live
  delivery_line: We’ll email you again when it’s on its way.
  collection_line: We’ll email you when it’s ready to collect at Aké Lagos.
- type: cta
  id: failed
  kicker: Failed
  title: Your payment didn’t go through
  body: Order {number} wasn’t paid, and no money was taken. Your cart is still saved, so you can try again with another card or another way to pay.
  buttons:
  - label: Try again
    href: /cart
    status: live
- type: cta
  id: not-finished
  kicker: Not finished
  title: Your payment isn’t finished yet
  body: 'We haven’t had confirmation from Paystack for order {number}. If you paid, it can take a minute: refresh this page, and watch for the receipt at {email}. If you left the payment page, your cart is still saved.'
  buttons:
  - label: Back to your cart
    href: /cart
    status: live
  - label: Email us
    href: mailto:office@akefestival.org
    status: live
- type: cta
  id: not-found
  kicker: Not found
  title: We couldn’t find that order
  body: If you’ve just paid, check your email for the receipt, or write to office@akefestival.org with your order number.
  buttons:
  - label: Back to the shop
    href: /shop
    status: live
---
