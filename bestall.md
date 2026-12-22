---
layout: default
title: Beställ
nav-menu: true
nav-order: 4
permalink: /bestall/
description: Skicka en förfrågan om en handgjord kopp, en skål eller en specialbeställning hos Studio Janerup.
---

<header>
  <h1>Beställ handgjord keramik</h1>
  <p>{{ page.description }}</p>
</header>

{% if site.tally_form_id and site.tally_form_id != "" %}
<iframe class="tally-form" data-tally-src="https://tally.so/embed/{{ site.tally_form_id }}?hideTitle=1&alignLeft=1&transparentBackground=1&dynamicHeight=1" loading="lazy" width="100%" height="600" title="Beställningsformulär"></iframe>
<script src="https://tally.so/widgets/embed.js" defer></script>
<noscript><p><a href="https://tally.so/r/{{ site.tally_form_id }}">Öppna beställningsformuläret</a></p></noscript>
{% else %}
{% assign items = site.products | where: "available", true | sort: "order" %}
<form class="order-form" id="order-form" method="post"{% if site.order_form_endpoint != "" %} action="{{ site.order_form_endpoint }}"{% endif %} data-mail="{{ site.email | split: '@' | first }}|{{ site.email | split: '@' | last }}">
  <div class="fields">
    <div class="field half"><label for="name">Namn</label><input type="text" name="name" id="name" required></div>
    <div class="field half"><label for="email">E-post</label><input type="email" name="email" id="email" required></div>
    <div class="field"><label for="phone">Telefon (valfritt)</label><input type="text" name="phone" id="phone"></div>
    <div class="field half">
      <label for="product">Produkt</label>
      <select name="product" id="product">
        {% for p in items %}<option value="{{ p.title }}">{{ p.title }}{% if p.price %} – {{ p.price }} kr{% endif %}</option>{% endfor %}
        <option value="Specialbeställning">Specialbeställning</option>
      </select>
    </div>
    <div class="field half"><label for="quantity">Antal</label><input type="number" name="quantity" id="quantity" min="1" value="1"></div>
    <div class="field"><label for="message">Meddelande</label><textarea name="message" id="message" rows="5"></textarea></div>
  </div>
  <ul class="actions"><li><input type="submit" value="Skicka beställning" class="button primary"></li></ul>
</form>
{% endif %}
