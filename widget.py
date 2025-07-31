from qgis.PyQt.QtCore import Qt
from qgis.PyQt.QtWidgets import QListWidgetItem


class LayerItem(QListWidgetItem):
    def __init__(self, layer):
        super().__init__(layer.name())
        self.setCheckState(Qt.CheckState.Unchecked)
        self.layer = layer

