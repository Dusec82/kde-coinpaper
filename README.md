# Coinpaper Live for Plasma 6 · 0.1.2

[Русский](README.ru.md) · [Bundled core](package/contents/core/origin.json) · [Credits](package/contents/core/ORIGIN.md)

A wallpaper with live USD charts for BTC, ETH and SOL. Select Aurora, Landscape,
Zen, Terminal or Blueprint and a 1H, 24H, 7D or 30D range for each display.

![Aurora](docs/Aurora.png)

[Download the wallpaper ZIP](https://github.com/Dusec82/kde-coinpaper/releases/download/v0.1.2/org.dusec.coinpaper-0.1.2.zip)

<details>
<summary>Other scenes with sample prices</summary>

| Landscape | Zen |
| --- | --- |
| ![Landscape](docs/Landscape-small.png) | ![Zen](docs/Zen-small.png) |
| Terminal | Blueprint |
| ![Terminal](docs/Terminal-small.png) | ![Blueprint](docs/Blueprint-small.png) |

</details>

## What's new in 0.1.2

With Coinpaper Core 0.1.3, Landscape faces north for cities south of the equator. The Sun and Moon rise on the right and set on the left.

If quotes are unavailable and exchange clocks consistently disagree with your computer, the wallpaper suggests checking the system date and time. Each screen keeps its last available quote.

## Installation

Coinpaper requires the Plasma 5 Support **executable** data engine for
Plasma 6 (plasma5support on Arch), Python 3 with SQLite and TLS, GNU timeout,
KPackage tools and a graphics backend supporting Qt Quick shaders. Adwaita Sans
and JetBrainsMono Nerd Font match the reference. No separate core installation is needed.

Download the wallpaper ZIP from the release assets and leave it compressed. In the download directory, run the following command as your desktop user without sudo.

```sh
kpackagetool6 -t Plasma/Wallpaper -i ./org.dusec.coinpaper-0.1.2.zip
```

Open Wallpaper in System Settings and choose Coinpaper Live as the wallpaper type.
Choose a display or apply to all. The Landscape scene uses the first city match in the
offline index. Try Moscow or Москва. An empty field defaults to Moscow.
The animation checkbox controls motion. Price updates continue with motion off.

If a desktop widget covers the latest quote time, enable **Center quote time** for that display. The stale data warning moves with it. Both stay on the right by default.

## Update and removal

To update an existing installation, run

```sh
kpackagetool6 -t Plasma/Wallpaper -u ./org.dusec.coinpaper-0.1.2.zip
```

Sign out of Plasma and back in to load the new version. If you extracted the ZIP, open the folder containing `metadata.json` and `contents/` and use `.` in place of the archive name. If the error shows an empty plugin name, check the file path. List installed wallpapers with `kpackagetool6 -t Plasma/Wallpaper -l`.

Switch all displays to another wallpaper before removing the package.

```sh
kpackagetool6 -t Plasma/Wallpaper -r org.dusec.coinpaper
```

## Data and limits

Plasma starts short Python jobs while the wallpaper is loaded. Each active
pair polls once a minute. Requests go to Coinbase, then Kraken or Bitstamp
on failure, with the instrument and time interval. No keys are needed. City
search is local. Snapshots remain under `$XDG_CACHE_HOME/kde-coinpaper`
(default `~/.cache/kde-coinpaper`) after removal. Offline data is marked stale
after 15 minutes. After a clock rollback, a valid response replaces a quote
more than 60 seconds ahead of the clock. A failed request retries on the next cycle.

If the wallpaper says “Check the system date and time”, check clock synchronization. Coinpaper keeps the last available quote and retries automatically.

MX Linux tests with Plasma 6.3.6 Wayland on alpha.3 covered 125%, 150% and 200% scaling, different scenes on two monitors and resume. Installation and settings migration for 0.1.0 were tested in isolated Plasma 6.8.3 Wayland sessions. Plasma process memory may stay elevated after repeated 4K monitor connections. In the lab, the allocator retained a substantial amount of free memory.

## Development

```sh
python3 build.py
python3 -B -m unittest discover -s tests -v
```

The build checks [core.lock](core.lock) and writes the ZIP to dist.
Run `python3 -B delivery.py ../coinpaper-core` to compare against the original
tag. To update or roll back from a clean checkout, append
`--update TAG FULL_COMMIT_SHA` to that command, then rebuild and retest.
Both tags must be present. The KDE package version changes separately.
See [automation](DELIVERY.md) and the [licenses](package/contents/core/ORIGIN.md).
