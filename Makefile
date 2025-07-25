#/***************************************************************************
# BenchSlicer
#
# Switch elevation of multiple layers
#							 -------------------
#		begin				: 2025-07-24
#		git sha				: $Format:%H$
#		copyright			: (C) 2025 by Basil Eric C. Rabi
#		email				: ericbasil.rabi@gmail.com
# ***************************************************************************/
#
#/***************************************************************************
# *																		 *
# *   This program is free software; you can redistribute it and/or modify  *
# *   it under the terms of the GNU General Public License as published by  *
# *   the Free Software Foundation; either version 2 of the License, or	 *
# *   (at your option) any later version.								   *
# *																		 *
# ***************************************************************************/

PLUGINNAME = bench_slicer

COMPILED_RESOURCE_FILES = resources.py

EXTRAS = metadata.txt icon.png

PLUGINDIR = $(HOME)/.local/share/QGIS/QGIS3/profiles/default/python/plugins/$(PLUGINNAME)

PY_FILES = \
	__init__.py \
	bench_slicer.py \
	bench_slicer_dockwidget.py

UI_FILES = bench_slicer_dockwidget_base.ui

RESOURCE_SRC=$(shell grep '^ *<file' resources.qrc | sed 's@</file>@@g;s/.*>//g' | tr '\n' ' ')

.PHONY: default
default:
	@echo "Switch elevation of multiple layers."

compile: $(COMPILED_RESOURCE_FILES)

%.py : %.qrc $(RESOURCES_SRC)
	pyrcc5 -o $*.py  $<

deploy: compile
	@echo "Installing plugin..."
	mkdir -p $(PLUGINDIR)
	cp -vf $(COMPILED_RESOURCE_FILES) $(PLUGINDIR)/
	cp -vf $(EXTRAS) $(PLUGINDIR)/
	cp -vf $(PY_FILES) $(PLUGINDIR)/
	cp -vf $(UI_FILES) $(PLUGINDIR)/

derase:
	rm -Rf $(PLUGINDIR)

zip: deploy dclean
	rm -f $(PLUGINNAME).zip
	cd $(PLUGINDIR); cd ..; zip -9r $(CURDIR)/$(PLUGINNAME).zip $(PLUGINNAME)

clean:
	rm $(COMPILED_RESOURCE_FILES)

