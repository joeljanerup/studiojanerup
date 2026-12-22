---
layout: page
title: Butik
nav-menu: false
nav-order: 3
permalink: /butik/
description: Keramik som går att beställa.
---

{% assign items = site.products | sort: "order" %}
{% if items.size == 0 %}
<p class="empty">Inga produkter just nu.</p>
{% else %}
<div class="products">
  {% for p in items %}
    {% include product-card.html product=p %}
  {% endfor %}
</div>
{% endif %}

Hittar du inget som passar? <a href="{{ "/bestall/" | relative_url }}">Skicka en förfrågan</a> om specialbeställning.
