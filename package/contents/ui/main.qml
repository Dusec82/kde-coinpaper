import QtQuick
import org.kde.plasma.plasmoid
import org.kde.plasma.plasma5support as Plasma
import "../core" as Core
import "../core/Market.js" as Market

WallpaperItem {
    id: root
    readonly property string symbol: ["BTC","ETH","SOL"].includes(configuration.Symbol) ? configuration.Symbol : "BTC"
    readonly property string period: ["1H","24H","7D","30D"].includes(configuration.Period) ? configuration.Period : "24H"
    readonly property string pair: symbol + " " + period
    readonly property string worker: "timeout 22s python3 -I -B '" + decodeURIComponent(Qt.resolvedUrl("../worker.py").toString().slice(7)).replace(/'/g, "'\\''") + "' "
    readonly property string request: worker + "poll " + pair
    readonly property string cached: worker + "cache " + pair
    // Pass only a percent-encoded argument, including shell metacharacters.
    readonly property string place: worker + "city " + encodeURIComponent((configuration.City || "Moscow").slice(0, 80))
        .replace(/[!'()*]/g, c => "%" + c.charCodeAt(0).toString(16))
    readonly property bool ru: Qt.locale().name.startsWith("ru")
    property double clock: Date.now()
    property var quote: null
    property var city: null
    property bool failed: false
    property bool clockSkew: false
    readonly property bool mismatch: !!quote && (quote.symbol !== symbol || quote.period !== period)
    // Plasma writes the symbol and period separately. Subscribe only once both settle.
    property string subscribed: ""
    onPairChanged: {
        failed = false
        clockSkew = false
        subscribe.restart()
    }
    Timer {
        id: subscribe
        interval: 180
        running: true
        onTriggered: root.subscribed = root.pair
    }
    onPlaceChanged: city = null
    Timer { interval: 10000; repeat: true; running: true; onTriggered: root.clock = Date.now() }

    Plasma.DataSource {
        engine: "executable"
        interval: 60000
        connectedSources: root.subscribed === root.pair ? [root.request] : []
        onNewData: (name, data) => root.receive(name, data)
    }
    Plasma.DataSource {
        engine: "executable"
        connectedSources: root.subscribed === root.pair ? [root.cached, root.place] : [root.place]
        onNewData: (name, data) => root.receive(name, data)
    }
    function receive(name, data) {
        if (name !== request && name !== cached && name !== place) return
        if (!("exit code" in data)) return
        try {
            const result = JSON.parse(data.stdout)
            if (name === place) {
                city = result[0] || null
                return
            }
            if (name === request) {
                failed = result.failed
                clockSkew = failed && result.clockSkew === true
            }
            if (!result.snapshot) return
            clock = Date.now()
            const next = Market.read(JSON.stringify(result.snapshot), clock/1000, symbol, symbol === "BTC" ? 0 : 2, period)
            // After a clock rollback the held snapshot can be ahead of valid responses.
            if (next && (!quote || quote.period !== period || quote.symbol !== symbol
                         || next.end > quote.end || quote.end > clock/1000 + 60))
                quote = next
        } catch (error) {
            if (name === request) {
                failed = true
                clockSkew = false
            }
        }
    }

    Rectangle { anchors.fill: parent; color: "#030e13" }
    Core.Stage {
        anchors.fill: parent
        mode: root.configuration.Scene || "Aurora"
        quote: root.quote
        city: root.city
        now: root.clock
        motion: root.configuration.Motion
        centerQuoteTime: root.configuration.CenterQuoteTime
        suspended: !root.visible
        staleText: root.ru ? "ДАННЫЕ УСТАРЕЛИ" : "STALE DATA"
    }
    Text {
        anchors.horizontalCenter: parent.horizontalCenter
        y: root.quote ? parent.height * 0.1 : (parent.height - height) / 2
        visible: root.clockSkew || !root.quote || (root.failed && root.mismatch)
        color: "#b2c2c6"
        text: root.clockSkew ? (root.ru ? "Проверьте дату и время на компьютере" : "Check the system date and time")
              : root.failed ? (root.ru ? "Нет данных · повтор через минуту" : "No data · retrying in one minute")
                          : (root.ru ? "Загрузка котировок…" : "Loading quotes…")
    }
}
