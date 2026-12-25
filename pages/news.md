---
route: /news
title: News
tab_title: News
description: ''
city: shared
side_menu:
- label: Stories
  href: '#stories'
- label: Interviews
  href: '#interviews'
- label: Newsletter
  href: '#newsletter'
- label: Socials
  href: '#socials'
- label: Ten Questions
  href: '#ten-questions'
hero:
  kicker: Aké news
  title: News
  lead: 'Every Aké story, Lagos and London: the festival in the press, interviews and reports.'
  buttons:
  - label: Subscribe now
    href: '#newsletter'
    status: live
  video:
    title: 14th edition of Aké Arts and Book Festival
    label: Watch ARISE News’s report on YouTube
    note: on TV
    press_ref: arise-news-report
blocks:
- type: cards
  id: stories
  kicker: ''
  title: Latest coverage
  lead: ''
  variant: ''
  source: posts
  filter:
    kind: story
  items: []
  buttons: []
  labels:
    more: More news
    flash: Flash news
    in_the_press: In the press
    count: '{n} stories on Aké'
    tags: Tags
    topics: Topics
    follow: Follow us
- type: cta
  id: coming-up
  kicker: Coming up
  title: More Aké stories as the line-up is announced
  body: Sign up to the newsletter and follow @akefestival to hear first.
  buttons: []
  labels:
  - Aké London · 3 July 2027
  - Aké News
- type: form
  id: newsletter
  form_ref: newsletter
  kicker: Newsletter
  title: The news, by email
  lead: The stories on this page, sent to you as they are published. Choose Lagos, London or both.
- type: cards
  id: interviews
  kicker: In conversation
  title: Guest interviews
  lead: ''
  variant: ''
  source: posts
  filter:
    kind: interview
  items: []
  buttons: []
- type: cards
  id: socials
  kicker: ''
  title: On our socials
  lead: ''
  variant: ''
  source: data/site.json#footer.social
  filter: {}
  items: []
  buttons: []
- type: cards
  id: ten-questions
  kicker: News series · Aké Lagos
  title: 'Ten Questions: how a post looks'
  lead: One-line bio, the book’s title in italics, and the session they appear in.
  variant: ''
  source: ''
  filter: {}
  items:
  - title: What was the first book you loved?
    body: ''
  - title: Where do you write?
    body: ''
  - title: What started this book?
    body: ''
  - title: Which character surprised you?
    body: ''
  - title: What did you cut that you miss?
    body: ''
  - title: Who do you read for courage?
    body: ''
  - title: What does Aké mean to you?
    body: ''
  - title: Which African writer should everyone read?
    body: ''
  - title: What are you reading now?
    body: ''
  - title: What is next?
    body: ''
  buttons: []
  labels:
    portrait: Guest portrait
    book: Book
    book_alt: Guest’s book
    name: Guest name
    buy: Buy the book
    answer: Short answer, a line or two.
---
