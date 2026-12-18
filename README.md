# Coinpaper Live for Plasma 6 · 0.1.0-alpha.3

[Русский](README.ru.md) · [Bundled core](package/contents/core/origin.json) · [Credits](package/contents/core/ORIGIN.md)

A wallpaper with live USD charts for BTC, ETH and SOL. Select Aurora, Landscape,
Zen, Terminal or Blueprint and a 1H, 24H, 7D or 30D range for each display.

## Test locally

Tested with Plasma 6.8.3, Qt 6.12.1 and Python 3.14 on Linux in a virtual KWin
Wayland session. Requires the Plasma 5 Support **executable** data engine for
Plasma 6 (plasma5support on Arch), Python 3 with SQLite and TLS, GNU timeout,
KPackage tools and a graphics backend supporting Qt Quick shaders. Adwaita Sans
and JetBrainsMono Nerd Font match the reference. No separate core installation is needed.

From the directory containing the ZIP, run as your desktop user:

```sh
kpackagetool6 -t Plasma/Wallpaper -i ./org.dusec.coinpaper-0.1.0-alpha.3.zip
```

Open Wallpaper in System Settings and choose Coinpaper Live as the wallpaper type.
Choose a display or apply to all. The city field uses the first match in the
offline index. Try Moscow or Москва. An empty field defaults to Moscow.
The animation checkbox controls motion. Price updates continue with motion off.

If a desktop widget covers the latest quote time, enable **Center quote time** for that display. The stale data warning moves with it. Both stay on the right by default.

To update, replace `-i` with `-u` and use the new ZIP. Switch all displays to
another wallpaper before removing the package.

```sh
kpackagetool6 -t Plasma/Wallpaper -r org.dusec.coinpaper
```

## Data and limits

Plasma starts short Python jobs while the wallpaper is loaded. Each active
pair polls once a minute. Requests go to Coinbase, then Kraken or Bitstamp
on failure, with the instrument and time interval. No keys are needed. City
search is local. Snapshots remain under `$XDG_CACHE_HOME/kde-coinpaper`
(default `~/.cache/kde-coinpaper`) after removal. Offline data is marked stale
after 15 minutes. A failed request retries on the next cycle. Sleep, physical
hotplug and performance on real desktops still need testing.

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
