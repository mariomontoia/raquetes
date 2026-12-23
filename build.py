"""Gera docs/ a partir da página em src/index.html e da base de dados local em src/."""
import json,pathlib,shutil
B=pathlib.Path(__file__).resolve().parent;P=B/'docs';P.mkdir(exist_ok=True)
s=(B/'src/index.html').read_text()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
r('</head><body>','<link rel="manifest" href="manifest.json"><link rel="apple-touch-icon" href="icon.png"><link rel="icon" href="icon.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Raquetes"><meta name="theme-color" content="#cc4318"><meta name="robots" content="noindex"></head><body>')
r('<div id="toast" role="status" hidden></div>\n','<div id="toast" role="status" hidden></div>\n'+(B/'src/local.html').read_text())
r('Não foi possível guardar. Confirme se foi convidado como Editor.','Não foi possível guardar. Feche e volte a abrir a aplicação.')
r("Verifique a ligação e tente outra vez.",'Tente outra vez.')
r('Ainda não foi possível abrir os registos. Verifique a ligação à internet.','Ainda não foi possível abrir os registos. Feche e volte a abrir a aplicação.')
r('<h2>Cópia de segurança</h2><p>Guarda todos os registos num ficheiro que abre no Excel ou no Numbers.</p><button id="csv">Guardar cópia</button>','<h2>Excel</h2><p>Cria uma tabela com todos os registos para abrir no Excel ou no Numbers.</p><button id="csv">Exportar tabela</button>')
r("</button>':''}`}};","</button>':''}<h2>Cópia de segurança</h2><p>Os registos estão só neste telemóvel. Guarde uma cópia no iCloud ou nos Ficheiros de vez em quando. ${lastCopy()}</p><div class=\"act\"><button id=\"bksave\" class=\"go\">Guardar cópia</button><button id=\"bkload\">Repor cópia</button></div><p id=\"bkmsg\" role=\"status\"></p>`}};")
(P/'index.html').write_text(s);shutil.copy(B/'src/sw.js',P/'sw.js');shutil.copy(B/'src/icon.png',P/'icon.png')
(P/'manifest.json').write_text(json.dumps({'name':'Raquetes encordoadas','short_name':'Raquetes','lang':'pt-PT','start_url':'./','display':'standalone','background_color':'#cc4318','theme_color':'#cc4318','icons':[{'src':'icon.png','sizes':'512x512','type':'image/png'}]},ensure_ascii=False))
