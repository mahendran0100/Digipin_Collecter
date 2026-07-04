import os
import pandas as pd

from qgis.PyQt.QtWidgets import (
    QAction,
    QDialog,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QFileDialog,
    QMessageBox,
    QStackedWidget,
    QScrollArea
)

from qgis.PyQt.QtCore import Qt

from qgis.PyQt.QtGui import (
    QFont,
    QIcon
)


# =========================================================
# MAIN PLUGIN CLASS
# =========================================================

class DigiPinPlugin:

    def __init__(self, iface):

        self.iface = iface

    # =====================================================
    # INIT GUI
    # =====================================================

    def initGui(self):

        icon_path = os.path.join(
            os.path.dirname(__file__),
            "icon.png"
        )

        self.action = QAction(
            QIcon(icon_path),
            "Digipin Collecter",
            self.iface.mainWindow()
        )

        self.action.triggered.connect(
            self.run
        )

        self.iface.addToolBarIcon(
            self.action
        )

        self.iface.addPluginToMenu(
            "&Digipin Collecter",
            self.action
        )

    # =====================================================
    # UNLOAD
    # =====================================================

    def unload(self):

        self.iface.removePluginMenu(
            "&Digipin Collecter",
            self.action
        )

        self.iface.removeToolBarIcon(
            self.action
        )

    # =====================================================
    # HELPERS
    # =====================================================

    def make_section_label(self, text):

        lbl = QLabel(text.upper())

        font = QFont()
        font.setPointSize(8)
        font.setBold(True)
        lbl.setFont(font)

        lbl.setStyleSheet(
            "color: #888; "
            "padding: 6px 0 2px 0;"
        )

        return lbl

    def make_divider(self):

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)

        line.setStyleSheet(
            "color: #ddd;"
        )

        return line

    def make_input(self, placeholder="", readonly=False):

        inp = QLineEdit()

        if placeholder:
            inp.setPlaceholderText(placeholder)

        if readonly:
            inp.setReadOnly(True)
            inp.setStyleSheet(
                "QLineEdit {"
                "  background: #f5f5f5;"
                "  border: 1px solid #ddd;"
                "  border-radius: 4px;"
                "  padding: 5px 8px;"
                "  color: #555;"
                "  font-size: 13px;"
                "}"
            )
        else:
            inp.setStyleSheet(
                "QLineEdit {"
                "  background: #fff;"
                "  border: 1px solid #ccc;"
                "  border-radius: 4px;"
                "  padding: 5px 8px;"
                "  font-size: 13px;"
                "}"
                "QLineEdit:focus {"
                "  border: 1px solid #1D9E75;"
                "}"
            )

        return inp

    def make_result_input(self):

        inp = QLineEdit()
        inp.setReadOnly(True)

        inp.setStyleSheet(
            "QLineEdit {"
            "  background: #E8F8F2;"
            "  border: 1px solid #9FE1CB;"
            "  border-radius: 4px;"
            "  padding: 5px 8px;"
            "  color: #0F6E56;"
            "  font-size: 14px;"
            "  font-weight: bold;"
            "  letter-spacing: 1px;"
            "}"
        )

        return inp

    def make_primary_btn(self, text):

        btn = QPushButton(text)

        btn.setStyleSheet(
            "QPushButton {"
            "  background: #1D9E75;"
            "  color: #fff;"
            "  border: none;"
            "  border-radius: 4px;"
            "  padding: 7px 12px;"
            "  font-size: 13px;"
            "  font-weight: bold;"
            "}"
            "QPushButton:hover {"
            "  background: #0F6E56;"
            "}"
            "QPushButton:pressed {"
            "  background: #085041;"
            "}"
        )

        return btn

    def make_secondary_btn(self, text):

        btn = QPushButton(text)

        btn.setStyleSheet(
            "QPushButton {"
            "  background: #f5f5f5;"
            "  color: #333;"
            "  border: 1px solid #ccc;"
            "  border-radius: 4px;"
            "  padding: 7px 12px;"
            "  font-size: 13px;"
            "}"
            "QPushButton:hover {"
            "  background: #e8e8e8;"
            "}"
            "QPushButton:pressed {"
            "  background: #ddd;"
            "}"
        )

        return btn

    def make_section_frame(self):

        frame = QFrame()

        frame.setStyleSheet(
            "QFrame {"
            "  background: #fff;"
            "  border: 1px solid #e0e0e0;"
            "  border-radius: 6px;"
            "}"
        )

        return frame

    # =====================================================
    # RUN
    # =====================================================

    def run(self):

        self.dialog = QDialog()

        self.dialog.setWindowTitle(
            "Digipin Collecter"
        )

        self.dialog.setMinimumWidth(460)

        self.dialog.setStyleSheet(
            "QDialog {"
            "  background: #f0f0f0;"
            "}"
            "QLabel {"
            "  background: transparent;"
            "  border: none;"
            "}"
        )

        main_layout = QVBoxLayout()
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(12, 12, 12, 12)

        # =================================================
        # HEADER
        # =================================================

        header_frame = self.make_section_frame()
        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(12, 10, 12, 10)

        title_lbl = QLabel("Digipin Collecter")
        title_font = QFont()
        title_font.setPointSize(13)
        title_font.setBold(True)
        title_lbl.setFont(title_font)
        title_lbl.setStyleSheet(
            "color: #1D9E75; border: none;"
        )

        sub_lbl = QLabel(
            "DigiPin Generator & Decoder  ·  v1.2.2"
        )
        sub_lbl.setStyleSheet(
            "color: #999; font-size: 11px; border: none;"
        )

        title_col = QVBoxLayout()
        title_col.setSpacing(2)
        title_col.addWidget(title_lbl)
        title_col.addWidget(sub_lbl)

        header_layout.addLayout(title_col)
        header_layout.addStretch()
        header_frame.setLayout(header_layout)

        main_layout.addWidget(header_frame)

        # =================================================
        # SINGLE GENERATE
        # =================================================

        gen_frame = self.make_section_frame()
        gen_layout = QVBoxLayout()
        gen_layout.setContentsMargins(12, 10, 12, 12)
        gen_layout.setSpacing(6)

        gen_layout.addWidget(
            self.make_section_label("Single Generate")
        )

        gen_layout.addWidget(
            self.make_divider()
        )

        coord_row = QHBoxLayout()
        coord_row.setSpacing(8)

        lat_col = QVBoxLayout()
        lat_col.setSpacing(3)
        lat_col.addWidget(QLabel("Latitude"))
        self.txtLat = self.make_input("e.g. 12.971599")
        lat_col.addWidget(self.txtLat)

        lon_col = QVBoxLayout()
        lon_col.setSpacing(3)
        lon_col.addWidget(QLabel("Longitude"))
        self.txtLon = self.make_input("e.g. 77.594566")
        lon_col.addWidget(self.txtLon)

        coord_row.addLayout(lat_col)
        coord_row.addLayout(lon_col)
        gen_layout.addLayout(coord_row)

        self.btnGenerate = self.make_primary_btn(
            "Generate DigiPin"
        )
        self.btnGenerate.clicked.connect(
            self.single_generate
        )
        gen_layout.addWidget(self.btnGenerate)

        gen_layout.addWidget(
            QLabel("Generated DigiPin")
        )
        self.txtDigiPin = self.make_result_input()
        gen_layout.addWidget(self.txtDigiPin)

        gen_frame.setLayout(gen_layout)
        main_layout.addWidget(gen_frame)

        # =================================================
        # SINGLE DECODE
        # =================================================

        dec_frame = self.make_section_frame()
        dec_layout = QVBoxLayout()
        dec_layout.setContentsMargins(12, 10, 12, 12)
        dec_layout.setSpacing(6)

        dec_layout.addWidget(
            self.make_section_label("Decode DigiPin")
        )

        dec_layout.addWidget(
            self.make_divider()
        )

        dec_layout.addWidget(QLabel("Input DigiPin"))
        self.txtInputDigiPin = self.make_input(
            "e.g. 39J-3KP-26T"
        )
        dec_layout.addWidget(self.txtInputDigiPin)

        self.btnDecode = self.make_secondary_btn(
            "Decode DigiPin"
        )
        self.btnDecode.clicked.connect(
            self.single_decode
        )
        dec_layout.addWidget(self.btnDecode)

        dec_layout.addWidget(
            QLabel("Decoded Latitude, Longitude")
        )
        self.txtOutputLatLong = self.make_result_input()
        dec_layout.addWidget(self.txtOutputLatLong)

        dec_frame.setLayout(dec_layout)
        main_layout.addWidget(dec_frame)

        # =================================================
        # BULK PROCESSING
        # =================================================

        bulk_frame = self.make_section_frame()
        bulk_layout = QVBoxLayout()
        bulk_layout.setContentsMargins(12, 10, 12, 12)
        bulk_layout.setSpacing(6)

        bulk_layout.addWidget(
            self.make_section_label("Bulk Processing")
        )

        bulk_layout.addWidget(
            self.make_divider()
        )

        self.btnLoad = self.make_secondary_btn(
            "Load CSV / Excel File"
        )
        self.btnLoad.clicked.connect(self.load_file)
        bulk_layout.addWidget(self.btnLoad)

        hint_lbl = QLabel(
            "Required columns — Generate: Lat/Latitude, "
            "Lon/Longitude   Decode: DigiPin"
        )
        hint_lbl.setStyleSheet(
            "color: #aaa; font-size: 11px; border: none;"
        )
        hint_lbl.setWordWrap(True)
        bulk_layout.addWidget(hint_lbl)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(8)

        self.btnBulkGenerate = self.make_primary_btn(
            "Bulk Generate DigiPin"
        )
        self.btnBulkGenerate.clicked.connect(
            self.bulk_generate
        )

        self.btnBulkDecode = self.make_secondary_btn(
            "Bulk Decode DigiPin"
        )
        self.btnBulkDecode.clicked.connect(
            self.bulk_decode
        )

        btn_row.addWidget(self.btnBulkGenerate)
        btn_row.addWidget(self.btnBulkDecode)
        bulk_layout.addLayout(btn_row)

        bulk_frame.setLayout(bulk_layout)
        main_layout.addWidget(bulk_frame)

        # =================================================
        # STATUS BAR
        # =================================================

        status_frame = self.make_section_frame()
        status_layout = QHBoxLayout()
        status_layout.setContentsMargins(12, 8, 12, 8)

        self.lblStatus = QLabel("No File Loaded")
        self.lblStatus.setStyleSheet(
            "color: #999; font-size: 12px; border: none;"
        )

        status_layout.addWidget(self.lblStatus)
        status_layout.addStretch()
        status_frame.setLayout(status_layout)
        main_layout.addWidget(status_frame)

        # =================================================
        # FOOTER ROW
        # =================================================

        footer_row = QHBoxLayout()
        footer_row.setSpacing(8)

        self.btnManual = self.make_secondary_btn(
            "User Manual"
        )
        self.btnManual.clicked.connect(self.show_manual)
        footer_row.addWidget(self.btnManual)

        main_layout.addLayout(footer_row)

        # =================================================
        # DEVELOPER CREDIT
        # =================================================

        dev_lbl = QLabel(
            "Developed by  Mahendran  |  mahendran0100@gmail.com"
        )
        dev_lbl.setAlignment(Qt.AlignCenter)
        dev_lbl.setStyleSheet(
            "color: #bbb; font-size: 11px; border: none;"
            "padding-top: 4px;"
        )

        main_layout.addWidget(dev_lbl)

        self.dialog.setLayout(main_layout)

        self.dialog.exec()

    # =====================================================
    # USER MANUAL
    # =====================================================

    def show_manual(self):

        dlg = QDialog(self.dialog)
        dlg.setWindowTitle("User Manual")
        dlg.setMinimumWidth(420)
        dlg.setMinimumHeight(480)

        dlg.setStyleSheet(
            "QDialog { background: #f0f0f0; }"
            "QLabel { background: transparent; border: none; }"
        )

        main = QVBoxLayout()
        main.setContentsMargins(0, 0, 0, 0)
        main.setSpacing(0)

        # ---------------------------------------------
        # HEADER
        # ---------------------------------------------

        header = QFrame()
        header.setStyleSheet(
            "QFrame { background: #1D9E75; }"
        )

        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(14, 12, 14, 12)
        header_layout.setSpacing(10)

        icon_lbl = QLabel("i")
        icon_lbl.setFixedSize(30, 30)
        icon_lbl.setAlignment(Qt.AlignCenter)
        icon_lbl.setStyleSheet(
            "background: rgba(255,255,255,0.2);"
            "border-radius: 15px;"
            "color: #fff;"
            "font-weight: bold;"
            "font-size: 14px;"
        )

        title_lbl = QLabel("Digipin Collecter - User Manual")
        title_font = QFont()
        title_font.setPointSize(11)
        title_font.setBold(True)
        title_lbl.setFont(title_font)
        title_lbl.setStyleSheet("color: #fff;")

        sub_lbl = QLabel("v1.2.2  DigiPin Generator & Decoder")
        sub_lbl.setStyleSheet(
            "color: rgba(255,255,255,0.75); font-size: 10px;"
        )

        title_col = QVBoxLayout()
        title_col.setSpacing(2)
        title_col.addWidget(title_lbl)
        title_col.addWidget(sub_lbl)

        header_layout.addWidget(icon_lbl)
        header_layout.addLayout(title_col)
        header.setLayout(header_layout)
        main.addWidget(header)

        # ---------------------------------------------
        # TAB BAR
        # ---------------------------------------------

        tab_bar = QFrame()
        tab_bar.setStyleSheet(
            "QFrame {"
            "  background: #fff;"
            "  border-bottom: 1px solid #e0e0e0;"
            "}"
        )

        tab_bar_layout = QHBoxLayout()
        tab_bar_layout.setContentsMargins(4, 0, 4, 0)
        tab_bar_layout.setSpacing(0)

        self.manual_tabs = []
        self.manual_pages = []

        tab_labels = [
            "Generate",
            "Decode",
            "Bulk",
            "Files",
            "About"
        ]

        for i, label in enumerate(tab_labels):

            btn = QPushButton(label)
            btn.setCheckable(True)
            btn.setProperty("tab_index", i)
            btn.setStyleSheet(
                "QPushButton {"
                "  background: transparent;"
                "  border: none;"
                "  border-bottom: 2px solid transparent;"
                "  padding: 8px 10px;"
                "  font-size: 12px;"
                "  color: #888;"
                "}"
                "QPushButton:checked {"
                "  color: #1D9E75;"
                "  border-bottom: 2px solid #1D9E75;"
                "  font-weight: bold;"
                "}"
            )
            btn.clicked.connect(
                lambda checked, idx=i: self.switch_manual_tab(idx)
            )

            self.manual_tabs.append(btn)
            tab_bar_layout.addWidget(btn)

        self.manual_tabs[0].setChecked(True)
        tab_bar.setLayout(tab_bar_layout)
        main.addWidget(tab_bar)

        # ---------------------------------------------
        # PAGES CONTAINER
        # ---------------------------------------------

        self.manual_stack = QStackedWidget()
        self.manual_stack.setStyleSheet(
            "QStackedWidget { background: #f0f0f0; }"
        )

        # ---- PAGE: GENERATE ----
        page_gen = QScrollArea()
        page_gen.setWidgetResizable(True)
        page_gen.setStyleSheet(
            "QScrollArea { border: none; background: #f0f0f0; }"
        )

        gen_inner = QFrame()
        gen_layout = QVBoxLayout()
        gen_layout.setContentsMargins(12, 12, 12, 12)
        gen_layout.setSpacing(8)

        gen_layout.addWidget(
            self.manual_card(
                "Single Generate",
                "1. Enter Latitude (e.g. 12.971599)\n"
                "2. Enter Longitude (e.g. 77.594566)\n"
                "3. Click Generate DigiPin\n"
                "   Result appears in the green output field"
            )
        )

        gen_layout.addWidget(
            self.manual_card(
                "Valid Coordinate Range",
                "Latitude :  2.5  to  38.5\n"
                "Longitude:  63.5  to  99.5"
            )
        )

        gen_layout.addStretch()
        gen_inner.setLayout(gen_layout)
        page_gen.setWidget(gen_inner)
        self.manual_stack.addWidget(page_gen)

        # ---- PAGE: DECODE ----
        page_dec = QScrollArea()
        page_dec.setWidgetResizable(True)
        page_dec.setStyleSheet(
            "QScrollArea { border: none; background: #f0f0f0; }"
        )

        dec_inner = QFrame()
        dec_layout = QVBoxLayout()
        dec_layout.setContentsMargins(12, 12, 12, 12)
        dec_layout.setSpacing(8)

        dec_layout.addWidget(
            self.manual_card(
                "Decode DigiPin",
                "1. Enter a DigiPin code\n"
                "   Format: XXX-XXX-XXXX  e.g. 39J-3KP-26T\n"
                "2. Click Decode DigiPin\n"
                "   Returns Latitude, Longitude as decimal values"
            )
        )

        dec_layout.addWidget(
            self.manual_card(
                "DigiPin Format",
                "XXX-XXX-XXXX\n"
                "Dashes are optional - both formats accepted"
            )
        )

        dec_layout.addStretch()
        dec_inner.setLayout(dec_layout)
        page_dec.setWidget(dec_inner)
        self.manual_stack.addWidget(page_dec)

        # ---- PAGE: BULK ----
        page_bulk = QScrollArea()
        page_bulk.setWidgetResizable(True)
        page_bulk.setStyleSheet(
            "QScrollArea { border: none; background: #f0f0f0; }"
        )

        bulk_inner = QFrame()
        bulk_layout = QVBoxLayout()
        bulk_layout.setContentsMargins(12, 12, 12, 12)
        bulk_layout.setSpacing(8)

        bulk_layout.addWidget(
            self.manual_card(
                "Bulk Generate",
                "Required columns:\n"
                "  Lat / Latitude\n"
                "  Lon / Long / Longitude\n\n"
                "Steps:\n"
                "  1. Load CSV / Excel File\n"
                "  2. Click Bulk Generate DigiPin\n\n"
                "Output:  output_digipin.xlsx"
            )
        )

        bulk_layout.addWidget(
            self.manual_card(
                "Bulk Decode",
                "Required column:\n"
                "  DigiPin  /  pin\n\n"
                "Steps:\n"
                "  1. Load CSV / Excel File\n"
                "  2. Click Bulk Decode DigiPin\n\n"
                "Output:  output_latlong.xlsx"
            )
        )

        bulk_layout.addStretch()
        bulk_inner.setLayout(bulk_layout)
        page_bulk.setWidget(bulk_inner)
        self.manual_stack.addWidget(page_bulk)

        # ---- PAGE: FILES ----
        page_files = QScrollArea()
        page_files.setWidgetResizable(True)
        page_files.setStyleSheet(
            "QScrollArea { border: none; background: #f0f0f0; }"
        )

        files_inner = QFrame()
        files_layout = QVBoxLayout()
        files_layout.setContentsMargins(12, 12, 12, 12)
        files_layout.setSpacing(8)

        files_layout.addWidget(
            self.manual_card(
                "Supported Input Formats",
                ".xlsx  -  Excel Workbook\n"
                ".csv   -  Comma Separated Values"
            )
        )

        files_layout.addWidget(
            self.manual_card(
                "Output Files",
                "output_digipin.xlsx  -  Bulk Generate result\n"
                "output_latlong.xlsx  -  Bulk Decode result\n\n"
                "Saved in the same folder as the input file"
            )
        )

        files_layout.addStretch()
        files_inner.setLayout(files_layout)
        page_files.setWidget(files_inner)
        self.manual_stack.addWidget(page_files)

        # ---- PAGE: ABOUT ----
        page_about = QScrollArea()
        page_about.setWidgetResizable(True)
        page_about.setStyleSheet(
            "QScrollArea { border: none; background: #f0f0f0; }"
        )

        about_inner = QFrame()
        about_layout = QVBoxLayout()
        about_layout.setContentsMargins(12, 12, 12, 12)
        about_layout.setSpacing(8)

        about_layout.addWidget(
            self.manual_card(
                "About",
                "Digipin Collecter is a QGIS plugin to generate\n"
                "and decode India Post DigiPin codes from\n"
                "geographic coordinates."
            )
        )

        dev_frame = self.make_section_frame()
        dev_layout = QHBoxLayout()
        dev_layout.setContentsMargins(12, 10, 12, 10)
        dev_layout.setSpacing(10)

        avatar = QLabel("M")
        avatar.setFixedSize(34, 34)
        avatar.setAlignment(Qt.AlignCenter)
        avatar.setStyleSheet(
            "background: #1D9E75;"
            "border-radius: 17px;"
            "color: #fff;"
            "font-weight: bold;"
            "font-size: 14px;"
        )

        name_lbl = QLabel("Mahendran")
        name_font = QFont()
        name_font.setPointSize(11)
        name_font.setBold(True)
        name_lbl.setFont(name_font)

        email_lbl = QLabel("mahendran0100@gmail.com")
        email_lbl.setStyleSheet(
            "color: #888; font-size: 11px;"
        )

        name_col = QVBoxLayout()
        name_col.setSpacing(2)
        name_col.addWidget(name_lbl)
        name_col.addWidget(email_lbl)

        ver_lbl = QLabel("v1.2.2")
        ver_lbl.setStyleSheet(
            "background: #E1F5EE;"
            "color: #0F6E56;"
            "border: 1px solid #9FE1CB;"
            "border-radius: 10px;"
            "padding: 2px 8px;"
            "font-size: 11px;"
        )

        dev_layout.addWidget(avatar)
        dev_layout.addLayout(name_col)
        dev_layout.addStretch()
        dev_layout.addWidget(ver_lbl)
        dev_frame.setLayout(dev_layout)
        about_layout.addWidget(dev_frame)

        about_layout.addStretch()
        about_inner.setLayout(about_layout)
        page_about.setWidget(about_inner)
        self.manual_stack.addWidget(page_about)

        main.addWidget(self.manual_stack)

        # ---------------------------------------------
        # CLOSE BUTTON
        # ---------------------------------------------

        close_btn = self.make_primary_btn("Close")
        close_btn.clicked.connect(dlg.accept)

        footer = QFrame()
        footer.setStyleSheet(
            "QFrame { background: #f0f0f0; }"
        )

        footer_layout = QVBoxLayout()
        footer_layout.setContentsMargins(12, 8, 12, 12)
        footer_layout.addWidget(close_btn)
        footer.setLayout(footer_layout)
        main.addWidget(footer)

        dlg.setLayout(main)
        dlg.exec()

    def switch_manual_tab(self, idx):

        for i, btn in enumerate(self.manual_tabs):
            btn.setChecked(i == idx)

        self.manual_stack.setCurrentIndex(idx)

    def manual_card(self, title, body):

        frame = self.make_section_frame()
        layout = QVBoxLayout()
        layout.setContentsMargins(12, 10, 12, 10)
        layout.setSpacing(6)

        title_lbl = QLabel(title)
        title_font = QFont()
        title_font.setPointSize(9)
        title_font.setBold(True)
        title_lbl.setFont(title_font)
        title_lbl.setStyleSheet(
            "color: #1D9E75;"
        )

        body_lbl = QLabel(body)
        body_lbl.setStyleSheet(
            "color: #444; font-size: 12px; line-height: 1.6;"
        )
        body_lbl.setWordWrap(True)

        layout.addWidget(title_lbl)
        layout.addWidget(body_lbl)
        frame.setLayout(layout)

        return frame

    # =====================================================
    # LOAD FILE
    # =====================================================

    def load_file(self):

        file_path, _ = QFileDialog.getOpenFileName(
            self.dialog,
            "Select File",
            "",
            "Excel Files (*.xlsx);;CSV Files (*.csv)"
        )

        if not file_path:
            return

        self.file_path = file_path

        self.lblStatus.setText(
            "Loaded: " + os.path.basename(file_path)
        )

        self.lblStatus.setStyleSheet(
            "color: #1D9E75; font-size: 12px; "
            "font-weight: bold; border: none;"
        )

    # =====================================================
    # SINGLE GENERATE
    # =====================================================

    def single_generate(self):

        try:

            lat = float(self.txtLat.text())
            lon = float(self.txtLon.text())

            digipin = self.generate_digipin_logic(
                lat,
                lon
            )

            self.txtDigiPin.setText(digipin)

        except Exception as e:

            QMessageBox.warning(
                self.dialog,
                "Error",
                str(e)
            )

    # =====================================================
    # SINGLE DECODE
    # =====================================================

    def single_decode(self):

        try:

            digipin = self.txtInputDigiPin.text()

            result = self.digipin_to_latlong(digipin)

            self.txtOutputLatLong.setText(result)

        except Exception as e:

            QMessageBox.warning(
                self.dialog,
                "Error",
                str(e)
            )

    # =====================================================
    # BULK GENERATE
    # =====================================================

    def bulk_generate(self):

        if not hasattr(self, 'file_path'):

            QMessageBox.warning(
                self.dialog,
                "Error",
                "Load file first"
            )

            return

        try:

            if self.file_path.endswith(".csv"):
                df = pd.read_csv(self.file_path)
            else:
                df = pd.read_excel(self.file_path)

            lat_col = None
            lon_col = None

            for col in df.columns:

                col_lower = str(col).strip().lower()

                if col_lower in ['latitude', 'lat']:
                    lat_col = col

                if col_lower in ['longitude', 'lon', 'long']:
                    lon_col = col

            if not lat_col or not lon_col:

                QMessageBox.warning(
                    self.dialog,
                    "Error",
                    "Latitude/Longitude columns not found"
                )

                return

            digipins = []

            total = len(df)

            for index, row in df.iterrows():

                lat = float(row[lat_col])
                lon = float(row[lon_col])

                digipin = self.generate_digipin_logic(
                    lat,
                    lon
                )

                digipins.append(digipin)

                self.lblStatus.setText(
                    "Processing " + str(index + 1) + "/" + str(total)
                )

            df['DigiPin'] = digipins

            output = os.path.join(
                os.path.dirname(self.file_path),
                "output_digipin.xlsx"
            )

            df.to_excel(output, index=False)

            QMessageBox.information(
                self.dialog,
                "Success",
                "Saved:\n" + output
            )

        except Exception as e:

            QMessageBox.critical(
                self.dialog,
                "Error",
                str(e)
            )

    # =====================================================
    # BULK DECODE
    # =====================================================

    def bulk_decode(self):

        if not hasattr(self, 'file_path'):

            QMessageBox.warning(
                self.dialog,
                "Error",
                "Load file first"
            )

            return

        try:

            if self.file_path.endswith(".csv"):
                df = pd.read_csv(self.file_path)
            else:
                df = pd.read_excel(self.file_path)

            digipin_col = None

            for col in df.columns:

                col_lower = str(col).strip().lower()

                if col_lower in ['digipin', 'pin']:
                    digipin_col = col

            if not digipin_col:

                QMessageBox.warning(
                    self.dialog,
                    "Error",
                    "DigiPin column not found"
                )

                return

            latitudes = []
            longitudes = []

            total = len(df)

            for index, row in df.iterrows():

                digipin = str(row[digipin_col])

                latlon = self.digipin_to_latlong(digipin)

                lat, lon = latlon.split(",")

                latitudes.append(lat.strip())
                longitudes.append(lon.strip())

                self.lblStatus.setText(
                    "Processing " + str(index + 1) + "/" + str(total)
                )

            df['Latitude'] = latitudes
            df['Longitude'] = longitudes

            output = os.path.join(
                os.path.dirname(self.file_path),
                "output_latlong.xlsx"
            )

            df.to_excel(output, index=False)

            QMessageBox.information(
                self.dialog,
                "Success",
                "Saved:\n" + output
            )

        except Exception as e:

            QMessageBox.critical(
                self.dialog,
                "Error",
                str(e)
            )

    # =====================================================
    # DIGIPIN GENERATOR
    # =====================================================

    def generate_digipin_logic(self, lat, lon):

        DIGIPIN_GRID = [
            ['F', 'C', '9', '8'],
            ['J', '3', '2', '7'],
            ['K', '4', '5', '6'],
            ['L', 'M', 'P', 'T']
        ]

        minLat = 2.5
        maxLat = 38.5

        minLon = 63.5
        maxLon = 99.5

        digipin = ""

        for i in range(10):

            latDiv = (maxLat - minLat) / 4
            lonDiv = (maxLon - minLon) / 4

            row = int((maxLat - lat) / latDiv)

            if row > 3:
                row = 3

            col = int((lon - minLon) / lonDiv)

            if col > 3:
                col = 3

            digipin += DIGIPIN_GRID[row][col]

            newMaxLat = maxLat - (latDiv * row)
            newMinLat = newMaxLat - latDiv

            newMinLon = minLon + (lonDiv * col)
            newMaxLon = newMinLon + lonDiv

            minLat = newMinLat
            maxLat = newMaxLat

            minLon = newMinLon
            maxLon = newMaxLon

        return digipin[:3] + "-" + digipin[3:6] + "-" + digipin[6:]

    # =====================================================
    # DIGIPIN TO LATLONG
    # =====================================================

    def digipin_to_latlong(self, digipin):

        DIGIPIN_GRID = [
            ['F', 'C', '9', '8'],
            ['J', '3', '2', '7'],
            ['K', '4', '5', '6'],
            ['L', 'M', 'P', 'T']
        ]

        digipin = str(digipin).replace("-", "")

        if len(digipin) != 10:
            return "0.000000,0.000000"

        minLat = 2.5
        maxLat = 38.5

        minLon = 63.5
        maxLon = 99.5

        for char in digipin:

            for r in range(4):

                for c in range(4):

                    if DIGIPIN_GRID[r][c] == char:

                        row = r
                        col = c

            latDiv = (maxLat - minLat) / 4
            lonDiv = (maxLon - minLon) / 4

            newMaxLat = (
                minLat + latDiv * (4 - row)
            )

            newMinLat = (
                minLat + latDiv * (3 - row)
            )

            newMinLon = (
                minLon + lonDiv * col
            )

            newMaxLon = newMinLon + lonDiv

            minLat = newMinLat
            maxLat = newMaxLat

            minLon = newMinLon
            maxLon = newMaxLon

        centerLat = (minLat + maxLat) / 2
        centerLon = (minLon + maxLon) / 2

        return (
            f"{centerLat:.6f},"
            f"{centerLon:.6f}"
        )
