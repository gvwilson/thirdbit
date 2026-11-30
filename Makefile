.DEFAULT: commands

QUARTO=q2

## commands: show available commands
commands:
	@grep -h -E '^##' ${MAKEFILE_LIST} | sed -e 's/## //g' | column -t -s ':'

## site: rebuild the site (quarto + slides) and copy into docs/
site:
	python bin/reading-list.py reading.csv src/reading-list.md
	cd src && $(QUARTO) render
	@$(MAKE) slides
	@$(MAKE) publish

## slides: build the talk slide decks with pandoc
slides:
	python bin/build-slides.py

## publish: copy the staging output into docs/ (preserving external HTML)
publish:
	@$(MAKE) sterile
	@rsync -a _site/ docs/
	@touch docs/.nojekyll

## serve: build and serve locally
serve:
	cd src && $(QUARTO) preview

## categories: show categories
categories:
	@python bin/find-tags.py

## count: count words in book
.PHONY: count
ifeq (${book},)
count:
	@echo "'book' not defined"
else
count:
	@python bin/count.py src/fiction/$${book}/index.md $${prev}
endif

## spelling: check spelling in book
.PHONY: spelling
ifeq (${book},)
spelling:
	@echo "'book' not defined"
else
spelling:
	@cat src/fiction/$${book}/index.md | aspell list | sort | uniq | diff - src/fiction/$${book}/words.txt
endif

## ----

## validate: check the generated HTML
validate:
	@html5validator --root docs \
	--blacklist btt js4ds mrsp sdxjs sdxpy \
	--ignore \
	'An "img" element must have an "alt" attribute' \
	'Attribute "markdown" not allowed on element' \
	'The "align" attribute on the "div" element is obsolete.' \
	'The "align" attribute on the "h2" element is obsolete.' \
	'The "align" attribute on the "p" element is obsolete.' \
	'The "align" attribute on the "td" element is obsolete.' \
	'The "align" attribute on the "th" element is obsolete.' \
	'The "bgcolor" attribute on the "td" element is obsolete.' \
	'The "cellpadding" attribute on the "table" element is obsolete.' \
	'The "center" element is obsolete.' \
	'The "font" element is obsolete.' \
	'The "frameborder" attribute on the "iframe" element is obsolete.' \
	'The "strike" element is obsolete.' \
	'The "tt" element is obsolete.' \
	'The "valign" attribute on the "td" element is obsolete.' \
	'The "valign" attribute on the "th" element is obsolete.' \
	'The "width" attribute on the "table" element is obsolete.' \
	'The "width" attribute on the "td" element is obsolete.' \
	'The "width" attribute on the "th" element is obsolete.' \
	--ignore-re 'Bad value ".+" for attribute "width" on element "img"'

## links: check links in local site
links:
	linkchecker --threads=50 -F csv http://localhost:8080

## clean: clean up stray files
clean:
	@find . -name '*~' -exec rm {} \;
	@find . -name '.DS_Store' -exec rm {} \;

## sterile: erase the site's generated content in docs/ (keeps external HTML)
sterile:
	@make clean
	@rm -rf docs/20*
	@rm -rf docs/about docs/aosa docs/archive docs/bib docs/blog
	@rm -rf docs/colophon docs/conduct docs/cv docs/fiction
	@rm -rf docs/ideas docs/license docs/packages docs/projects
	@rm -rf docs/reading-list docs/references docs/sdx docs/shapers-and-bots
	@rm -rf docs/talks docs/words
	@rm -f docs/index.html docs/404.html docs/atom.xml
