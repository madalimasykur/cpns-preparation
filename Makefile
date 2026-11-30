PYTHON ?= python3
XELATEX ?= xelatex
BUILD_DIR := .build/twk-pdf
PDF_DIR := skd-cpns-materi/dokumen-belajar/pdf
PDF_NAME := ringkasan-twk-ketatanegaraan-dan-sejarah.pdf

.PHONY: help pdf clean

help:
	@echo "make pdf    Build the TWK summary PDF from its Markdown chapters"
	@echo "make clean  Remove generated build files (keeps the final PDF)"

pdf:
	@command -v $(PYTHON) >/dev/null || { echo "Missing Python 3"; exit 1; }
	@command -v $(XELATEX) >/dev/null || { echo "Missing XeLaTeX (install TeX Live or MiKTeX)"; exit 1; }
	@mkdir -p $(BUILD_DIR) $(PDF_DIR)
	$(PYTHON) tools/build_twk_pdf.py --output $(BUILD_DIR)/ringkasan-twk.tex
	cd $(BUILD_DIR) && $(XELATEX) -interaction=nonstopmode -halt-on-error ringkasan-twk.tex >/dev/null
	cd $(BUILD_DIR) && $(XELATEX) -interaction=nonstopmode -halt-on-error ringkasan-twk.tex >/dev/null
	cp $(BUILD_DIR)/ringkasan-twk.pdf $(PDF_DIR)/$(PDF_NAME)
	@echo "Created $(PDF_DIR)/$(PDF_NAME)"

clean:
	rm -rf $(BUILD_DIR)
