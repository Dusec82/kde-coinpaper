import QtQuick
import QtQuick.Controls as QQC
import org.kde.kirigami as Kirigami

Kirigami.FormLayout {
    id: form
    property var configDialog
    property var wallpaperConfiguration
    signal configurationChanged()
    twinFormLayouts: typeof parentLayout !== "undefined" ? [parentLayout] : []
    property alias formLayout: form
    property string cfg_Scene
    property string cfg_Symbol
    property string cfg_Period
    property alias cfg_Motion: animation.checked
    property alias cfg_CenterQuoteTime: centerTime.checked
    property alias cfg_City: city.text
    readonly property bool ru: Qt.locale().name.startsWith("ru")
    QQC.ComboBox {
        Kirigami.FormData.label: form.ru ? "Сцена" : "Scene"
        model: ["Aurora","Landscape","Zen","Terminal","Blueprint"]
        currentIndex: model.indexOf(form.cfg_Scene)
        onActivated: form.cfg_Scene = currentText
    }
    QQC.ComboBox {
        Kirigami.FormData.label: form.ru ? "Актив" : "Asset"
        model: ["BTC","ETH","SOL"]
        currentIndex: model.indexOf(form.cfg_Symbol)
        onActivated: form.cfg_Symbol = currentText
    }
    QQC.ComboBox {
        Kirigami.FormData.label: form.ru ? "Диапазон" : "Range"
        model: ["1H","24H","7D","30D"]
        currentIndex: model.indexOf(form.cfg_Period)
        onActivated: form.cfg_Period = currentText
    }
    QQC.TextField {
        id: city
        Kirigami.FormData.label: form.ru ? "Город" : "City"
        maximumLength: 80
        placeholderText: form.ru ? "Москва" : "Moscow"
    }
    QQC.CheckBox {
        id: animation
        text: form.ru ? "Анимация" : "Animation"
    }
    QQC.CheckBox {
        id: centerTime
        text: form.ru ? "Время котировки по центру" : "Center quote time"
    }
}
