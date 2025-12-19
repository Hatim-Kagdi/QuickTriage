import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QTextEdit, QMessageBox, QProgressBar
from PyQt5.QtCore import QTimer
from src import (
    system_info, process_scanner, ioc_loader, report_writer, login_timeline, network_monitor,
    attack_analyzer, visualizer, file_analyzer, registry_scanner, event_log_parser,
    risk_scorer, ioc_enricher, timeline_builder, pdf_exporter
)

class TriageTool(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QuickTriage - Cyber Triage Tool")
        self.setGeometry(100, 100, 800, 600)

        self.layout = QVBoxLayout()
        self.output = QTextEdit()
        self.output.setReadOnly(True)

        self.progress = QProgressBar()
        self.progress.setMaximum(100)

        self.btn_run_all = QPushButton("Run Full Triage")
        self.btn_run_all.clicked.connect(self.run_all_scans)

        self.btn_dashboard = QPushButton("Show Dashboard")
        self.btn_dashboard.clicked.connect(self.show_dashboard)

        self.btn_report = QPushButton("Generate Report")
        self.btn_report.clicked.connect(self.generate_report)

        self.btn_pdf = QPushButton("Export PDF")
        self.btn_pdf.clicked.connect(self.export_pdf)

        self.layout.addWidget(self.btn_run_all)
        self.layout.addWidget(self.btn_report)
        self.layout.addWidget(self.btn_pdf)
        self.layout.addWidget(self.btn_dashboard)
        self.layout.addWidget(self.progress)
        self.layout.addWidget(self.output)
        self.setLayout(self.layout)

        self.results = {
            "system_info": "",
            "suspicious_processes": [],
            "login_timeline": "",
            "network_connections": "",
            "attack_summary": "",
            "risk_score": "",
            "ioc_enrichment": "",
            "attack_timeline": "",
            "file_anomalies": "",
            "registry_entries": "",
            "event_logs": ""
        }

    def run_all_scans(self):
        self.output.append("🔍 Running full triage scan...\n")
        QApplication.processEvents()
        self.progress.setValue(0)

        info = system_info.get_system_info()
        self.results["system_info"] = info
        self.output.append("✅ System Info Collected:\n" + info + "\n")
        self.progress.setValue(10)
        QApplication.processEvents()

        iocs = ioc_loader.load_iocs("iocs/hashes.txt")
        suspicious = process_scanner.scan_processes(iocs)
        self.results["suspicious_processes"] = suspicious
        if suspicious:
            self.output.append("⚠️ Suspicious Processes Found:\n")
            for proc in suspicious:
                self.output.append(f"- {proc['name']} ({proc['path']}) → {proc['hash']}")
        else:
            self.output.append("✅ No suspicious processes found.\n")
        self.progress.setValue(25)
        QApplication.processEvents()

        timeline = login_timeline.get_login_timeline()
        self.results["login_timeline"] = timeline
        self.output.append("📅 Login Timeline:\n" + timeline + "\n")
        self.progress.setValue(35)
        QApplication.processEvents()

        net_data = network_monitor.get_network_connections()
        self.results["network_connections"] = net_data
        self.output.append("🌐 Network Connections:\n" + net_data + "\n")
        self.progress.setValue(45)
        QApplication.processEvents()

        enriched = ioc_enricher.enrich_iocs(self.results["suspicious_processes"])
        self.results["ioc_enrichment"] = enriched
        self.output.append("🌐 IOC Enrichment:\n" + enriched + "\n")
        self.progress.setValue(55)
        QApplication.processEvents()

        timeline = timeline_builder.build_timeline(self.results)
        self.results["attack_timeline"] = timeline
        self.output.append("🕰️ Attack Timeline:\n" + timeline + "\n")
        self.progress.setValue(65)
        QApplication.processEvents()

        risk = risk_scorer.calculate_risk(self.results)
        self.results["risk_score"] = risk
        self.output.append("🧮 Risk Assessment:\n" + risk + "\n")
        self.progress.setValue(75)
        QApplication.processEvents()

        attack_summary = attack_analyzer.analyze(self.results)
        self.results["attack_summary"] = attack_summary
        self.output.append("🕵️ Attack Summary:\n" + attack_summary + "\n")
        self.progress.setValue(80)
        QApplication.processEvents()

        file_data = file_analyzer.scan_file_system()
        self.results["file_anomalies"] = file_data
        self.output.append("🗂️ File System Anomalies:\n" + file_data + "\n")
        self.progress.setValue(85)
        QApplication.processEvents()

        reg_data = registry_scanner.scan_registry()
        self.results["registry_entries"] = reg_data
        self.output.append("🧠 Registry Autoruns:\n" + reg_data + "\n")
        self.progress.setValue(90)
        QApplication.processEvents()

        # Uncomment if event log parser is ready
        # event_data = event_log_parser.parse_event_logs()
        # self.results["event_logs"] = event_data
        # self.output.append("📜 Event Log Findings:\n" + event_data + "\n")

        self.output.append("✅ Triage scan complete.\n")
        self.progress.setValue(100)
        QApplication.processEvents()

    def show_dashboard(self):
        canvas = visualizer.get_dashboard_canvas(self.results)
        self.layout.addWidget(canvas)
        canvas.draw()

    def generate_report(self):
        report_writer.write_report("reports/report.txt", self.results)
        QMessageBox.information(self, "Report Generated", "Report saved to reports/report.txt")
        self.output.append("📄 Report generated successfully.\n")

    def export_pdf(self):
        pdf_exporter.export_to_pdf(self.results)
        QMessageBox.information(self, "PDF Exported", "PDF saved to reports/report.pdf")
        self.output.append("📄 AI-powered PDF exported successfully.\n")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TriageTool()
    window.show()
    sys.exit(app.exec_())