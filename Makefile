XSLTPROC=java -jar build/saxon8.jar

all: ucum.html ucum-cs.units ucum-ci.units ucum-essence.xml

ucum.html: ucum.xml build/V3mLayoutHTML20.xsl
	$(XSLTPROC) -o $@ $^

ucum.xml: ucum-source.xml build/v3dt-v3pub.xsl
	$(XSLTPROC) -o $@ $^

ucum-essence.xml: ucum-source.xml build/ucum-winnow.xsl
	$(XSLTPROC) -o $@ $^

ucum-cs.units: ucum-source.xml build/ucum-oldfile.xsl
	$(XSLTPROC) -o $@ $^ case="sensitive"

ucum-ci.units: ucum-source.xml build/ucum-oldfile.xsl
	$(XSLTPROC) -o $@ $^ case="insensitive"

validate: ucum-source.xml build/validate-source.py
	python3 build/validate-source.py -v

test: all
	python3 build/validate-source.py -v
	python3 build/test-outputs.py -v
	cp ucum-essence.xml build/ucum-essence.xml
	cd build && java -jar saxon8.jar -o /tmp/ucum-test-format-out.xml test-format.xml test-format.xsl
	rm -f build/ucum-essence.xml
	@if [ -f build/test-format-baseline.xml ]; then \
	  diff /tmp/ucum-test-format-out.xml build/test-format-baseline.xml && echo "Format baseline: OK"; \
	else \
	  echo "No baseline yet — writing build/test-format-baseline.xml"; \
	  cp /tmp/ucum-test-format-out.xml build/test-format-baseline.xml; \
	fi

update-baseline: all
	cp ucum-essence.xml build/ucum-essence.xml
	cd build && java -jar saxon8.jar -o test-format-baseline.xml test-format.xml test-format.xsl
	rm -f build/ucum-essence.xml
	@echo "Baseline updated."

clean:
	rm -f *~ ucum.xml ucum-cs.units ucum-ci.units ucum.html ucum-essence.xml

