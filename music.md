---
layout: default
title: Music
permalink: /music/
---

<div class="main-content">
  <h2 id="playlists">Playlists</h2>
  <ul class="post-list" aria-labelledby="playlists">
    {% for playlist in site.data.playlists %}
      <li><a class="post-title" href="{{ '/music/playlist/' | append: playlist.slug | append: '/' | relative_url }}">{{ playlist.title }}</a></li>
    {% endfor %}
  </ul>

  <h2 id="songs">Songs</h2>
  <ul class="post-list" aria-labelledby="songs">
    {% assign sorted_music = site.music | sort: "date" | reverse %}
    {% for track in sorted_music %}
      <li>
        <div class="post-item">
          {% if track.date %}
          <span class="post-date">{{ track.date | date: "%Y.%m.%d" }}</span>
          {% endif %}
          <a class="post-title" href="{{ track.url | relative_url }}">{{ track.title }}</a>
          {% if track.artist %}
          <span class="post-meta">by {{ track.artist }}</span>
          {% endif %}
        </div>
      </li>
    {% endfor %}
  </ul>
</div>