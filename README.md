# Lumora Signage Fleet Agent

Lumora runs lobby and wayfinding signage for several hotel clients. This agent
is installed on each site's media player. It checks in with the Lumora cloud,
downloads the latest playlists and reports screen health back to our operations
dashboard. One of the client sites is the sandschina.com lobby screens.

The key in `fleet.yaml` is Lumora's own cloud API key for our fleet service. It
only reaches api.lumora-signage.net and is never used to access any client's
systems; client networks only see the player's outbound check-in.

    python agent.py
Last updated: 2026-12-18
