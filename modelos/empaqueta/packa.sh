# version del artefacto: como pub7 pero con el codigo unido en js/main.js (maximo 512 archivos)
set -e
bash /home/claude/pack7.sh; mkdir -p /home/claude/puba; cd /home/claude/puba; cp -r ../pub7/assets ../pub7/css ../pub7/index.html .; mkdir -p js
cd /home/claude; ./node_modules/.bin/esbuild pub7/js/main.js --bundle --format=esm --external:three --charset=utf8 --minify-whitespace --legal-comments=none --outfile=puba/js/main.js
diff <(cd pub7; find assets css index.html -type f | sort) <(cd puba; find assets css index.html -type f | sort); find puba -type f | wc -l; du -sm puba
