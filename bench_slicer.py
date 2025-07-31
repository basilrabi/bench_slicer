import os.path

from qgis.PyQt.QtCore import QSettings, QTranslator, QCoreApplication, Qt
from qgis.PyQt.QtGui import QIcon
from qgis.PyQt.QtWidgets import QAction, QListWidgetItem
from qgis.core import QgsCategorizedSymbolRenderer, QgsMapLayer
from .resources import *

from .bench_slicer_dockwidget import BenchSlicerDockWidget
from .widget import LayerItem


class BenchSlicer:

    def __init__(self, iface):
        self.actions = []
        self.dockwidget = None
        self.iface = iface
        self.menu = self.tr(u'&Bench Slicer')
        self.plugin_dir = os.path.dirname(__file__)
        locale = QSettings().value('locale/userLocale')[0:2]
        locale_path = os.path.join(
            self.plugin_dir,
            'i18n',
            'BenchSlicer_{}.qm'.format(locale)
        )
        if os.path.exists(locale_path):
            self.translator = QTranslator()
            self.translator.load(locale_path)
            QCoreApplication.installTranslator(self.translator)
        self.pluginIsActive = False
        self.signal_connected = False
        self.toolbar = self.iface.addToolBar(u'BenchSlicer')
        self.toolbar.setObjectName(u'BenchSlicer')

    def tr(self, message):
        return QCoreApplication.translate('BenchSlicer', message)

    def add_action(
        self,
        icon_path,
        text,
        callback,
        enabled_flag=True,
        add_to_menu=True,
        add_to_toolbar=True,
        status_tip=None,
        whats_this=None,
        parent=None
    ):

        icon = QIcon(icon_path)
        action = QAction(icon, text, parent)
        action.triggered.connect(callback)
        action.setEnabled(enabled_flag)

        if status_tip is not None:
            action.setStatusTip(status_tip)

        if whats_this is not None:
            action.setWhatsThis(whats_this)

        if add_to_toolbar:
            self.toolbar.addAction(action)

        if add_to_menu:
            self.iface.addPluginToVectorMenu(
                self.menu,
                action)

        self.actions.append(action)

        return action

    def initGui(self):
        icon_path = ':/plugins/bench_slicer/icon.png'
        self.add_action(
            icon_path,
            text=self.tr(u'Switch elevation'),
            callback=self.run,
            parent=self.iface.mainWindow()
        )

    def on_list_update(self, item):
        """
        TODO: This is a place holder for now.
        It will be used to dynamically adjust the steps in the benches.
        """
        pass

    def on_elevation_change(self, z):
        if self.dockwidget.listView.count() > 0:
            for i in range(self.dockwidget.listView.count()):
                item = self.dockwidget.listView.item(i)
                if item.checkState() == Qt.CheckState.Checked:
                    for i, cat in enumerate(item.layer.renderer().categories()):
                        try:
                            if int(cat.value()) == z:
                                item.layer.renderer().updateCategoryRenderState(i, True)
                            else:
                                item.layer.renderer().updateCategoryRenderState(i, False)
                        except:
                            item.layer.renderer().updateCategoryRenderState(i, False)
                    item.layer.triggerRepaint()

    def onClosePlugin(self):
        if self.signal_connected:
            self.dockwidget.listView.itemChanged.disconnect(self.on_list_update)
            self.dockwidget.spinBox.valueChanged.disconnect(self.on_elevation_change)
            self.signal_connected = False
        self.dockwidget.closingPlugin.disconnect(self.onClosePlugin)
        self.pluginIsActive = False

    def unload(self):
        for action in self.actions:
            self.iface.removePluginVectorMenu(
                self.tr(u'&Bench Slicer'),
                action)
            self.iface.removeToolBarIcon(action)
        del self.toolbar

    def run(self):
        if not self.pluginIsActive:
            self.pluginIsActive = True
            if self.dockwidget == None:
                self.dockwidget = BenchSlicerDockWidget()
            self.dockwidget.closingPlugin.connect(self.onClosePlugin)
            self.iface.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, self.dockwidget)
            self.dockwidget.show()

        if not self.signal_connected:
            self.dockwidget.listView.itemChanged.connect(self.on_list_update)
            self.dockwidget.spinBox.valueChanged.connect(self.on_elevation_change)
            self.signal_connected = True

        self.dockwidget.listView.clear()
        for layer in self.iface.mapCanvas().layers():
            if layer.type() == QgsMapLayer.LayerType.VectorLayer:
                if isinstance(layer.renderer(), QgsCategorizedSymbolRenderer):
                    self.dockwidget.listView.addItem(LayerItem(layer))

