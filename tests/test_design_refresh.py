"""Desktop design must remain readable, scalable and theme aware."""
import unittest
from test_settings_dialog import HAVE_QT


@unittest.skipUnless(HAVE_QT, 'Qt unavailable')
class DesignTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def test_fonts_and_all_theme_palettes(self):
        from unittest.mock import Mock
        from core.theme_manager import ThemeManager
        old_font, old_palette, old_style = self.app.font(), self.app.palette(), self.app.styleSheet()
        self.addCleanup(self.app.setFont, old_font)
        self.addCleanup(self.app.setPalette, old_palette)
        self.addCleanup(self.app.setStyleSheet, old_style)
        settings = Mock()
        settings.get.side_effect = lambda key, default=None: default
        manager = ThemeManager(settings)
        for name in ('light', 'dark', 'contrast', 'system'):
            manager.set_theme(name)
            self.assertGreaterEqual(self.app.font().pointSizeF(), 11)
            stylesheet = manager.get_button_tab_stylesheet()
            self.assertIn('QMenu::item', stylesheet)
            self.assertIn('QPlainTextEdit', stylesheet)
            self.assertNotIn('QWidget { font-size: 13px;', stylesheet)
        manager.set_theme('contrast')
        self.assertEqual(manager.get_color('window_bg'), '#000000')
        self.assertEqual(manager.get_color('accent'), '#FFFF00')

    def test_new_vector_icons_render_in_light_and_dark_colors(self):
        from core.ui_icons import icon
        for name in ('search', 'heart', 'home', 'car'):
            for color in ('#172e43', '#ffffff'):
                self.assertFalse(icon(name, color).pixmap(24, 24).isNull())

    def test_vector_icons_render_at_fractional_and_high_dpi(self):
        from PySide6.QtCore import QSize
        from core.ui_icons import icon
        for ratio in (1.0, 1.25, 1.5, 2.0, 3.0):
            image = icon('search', '#172e43').pixmap(QSize(32, 32), ratio)
            self.assertFalse(image.isNull())
            self.assertGreaterEqual(image.width(), round(32 * ratio))
            self.assertAlmostEqual(image.devicePixelRatio(), ratio, places=2)
        # Beyond the previous maximum 64px raster bucket: still native rendering.
        image = icon('heart', '#ffffff').pixmap(192, 192)
        self.assertEqual(image.width(), 192)

    def test_app_marks_are_painted_from_vector_not_scaled_bitmaps(self):
        from core.vector_graphics import VectorMark
        from core.app_icon import ICON_SVG
        widget = VectorMark(ICON_SVG, 64)
        self.addCleanup(widget.deleteLater)
        self.assertTrue(widget.renderer.isValid())
        self.assertFalse(widget.grab().isNull())

    def test_season_preview_uses_device_pixels(self):
        import tempfile
        from pathlib import Path
        from PySide6.QtGui import QImage, QColor
        from core.seasonal_options import SeasonalOptions
        with tempfile.TemporaryDirectory() as folder:
            path = str(Path(folder) / 'large.png')
            image = QImage(2400, 1200, QImage.Format.Format_RGB32)
            image.fill(QColor('green'))
            image.save(path)
            widget = SeasonalOptions({'season_images': {'winter': path}})
            self.addCleanup(widget.deleteLater)
            picture = widget.preview.pixmap()
            self.assertFalse(picture.isNull())
            self.assertAlmostEqual(picture.devicePixelRatio(), widget.devicePixelRatioF())
            self.assertLessEqual(picture.width(), round(320 * widget.devicePixelRatioF()))
            self.assertLessEqual(picture.height(), round(100 * widget.devicePixelRatioF()))

    def test_list_view_places_settings_and_legend_in_adaptive_cards(self):
        import tempfile
        from pathlib import Path
        from plugins.lista.view import SemesterlistaView
        from core.ui_layout import AdaptiveColumns

        with tempfile.TemporaryDirectory() as folder:
            roster = Path(folder) / 'Anstallda.txt'
            roster.write_text('Anna Andersson\n', encoding='utf-8')

            class PluginStub:
                FIXED_MODE = 'Semesterlista'
                DEFAULT_LIST_FILE = str(roster)

                def __init__(self):
                    self.settings = {'last_file': str(roster)}

                def _save_settings(self):
                    pass

            view = SemesterlistaView(PluginStub())
            self.addCleanup(view.deleteLater)
            columns = view._content_columns
            self.assertIsInstance(columns, AdaptiveColumns)
            self.assertEqual(columns.count(), 2)
            self.assertIsNotNone(view._settings_group)
            self.assertIsNotNone(view._legend_group)
            self.assertEqual(columns.columns(520), 1)
            min_card_width = max(340, columns.minimumSize().width())
            wide_width = 2 * min_card_width + columns.spacing()
            self.assertEqual(columns.columns(wide_width), 2)
            self.assertEqual(columns.columns(wide_width - 1), 1)
            self.assertEqual(columns.spacing(), 20)

    def test_hidden_adaptive_group_occupies_no_row(self):
        from core.ui_layout import AdaptiveColumns
        from PySide6.QtWidgets import QWidget, QLabel
        parent = QWidget()
        self.addCleanup(parent.deleteLater)
        layout = AdaptiveColumns(parent)
        first, second = QLabel('First'), QLabel('Second')
        layout.addWidget(first)
        layout.addWidget(second)
        before = layout.heightForWidth(400)
        second.hide()
        self.assertLess(layout.heightForWidth(400), before)
