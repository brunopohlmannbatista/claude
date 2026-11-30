import json, pathlib
OUT = pathlib.Path(__file__).parent

LIVROS = [
 dict(slug="meu-primeiro-bitcoin", titulo="Meu Primeiro Bitcoin", sub="A aventura de Léo para realizar seu grande sonho",
  idade="6 a 10 anos", emoji="🌳", bg="#14213d", bg2="#0b1428", acc="#f7931a", acc2="#ffd23f", ink="#ffffff", card="#1e2f55",
  chamada="Seu filho vai aprender a transformar um sonho em plano.",
  aprende=[("🐷","Poupar","Guardar um pouquinho hoje para ter algo maior amanhã."),
           ("🍪","Empreender","Léo cria sua própria marca de biscoitos para cães."),
           ("✋","Dizer “agora não”","Abrir mão do videogame pelo sonho maior."),
           ("🎯","Planejar metas","Fazer a conta e chegar aos R$ 350 da casa na árvore."),
           ("🧺","Dinheiro digital","O que é Bitcoin e por que não pôr todos os ovos na mesma cesta."),
           ("💪","Não desistir","Cada biscoito queimado vira uma lição.")],
  ganha=["Paciência","Autonomia","Confiança","Conversa sobre dinheiro em família"],
  frase="O dinheiro é uma ferramenta, mas o verdadeiro tesouro é o que aprendemos no caminho."),
 dict(slug="a-fabrica-de-sentimentos", titulo="A Fábrica de Sentimentos", sub="A aventura de Nanda para entender o coração",
  idade="6 a 10 anos", emoji="💛", bg="#3d1a78", bg2="#26104f", acc="#ffd23f", acc2="#ff7aa8", ink="#ffffff", card="#4d2690",
  chamada="Seu filho vai aprender a ser o gerente das próprias emoções.",
  aprende=[("😊","Dar nome ao que sente","Alegria, Tristeza, Raiva e Medo viram operários da fábrica."),
           ("🎈","Respiração do Balão","Um jeito simples de se acalmar na hora da raiva."),
           ("🤗","Autoabraço","O “campo de força” para se sentir seguro e corajoso."),
           ("🙏","Pedir desculpas","Consertar o que quebrou, em vez de brigar."),
           ("🌉","Empatia","Se colocar no lugar do outro e brigar menos."),
           ("🍎","Hábitos saudáveis","Pausas, menos telas, sono, água, fruta e leitura.")],
  ganha=["Calma","Coragem","Autoconhecimento","Gentileza com os outros"],
  frase="Todos os sentimentos são importantes. Juntos, criam a música mais linda: a do seu coração."),
 dict(slug="meu-dia-com-jesus", titulo="Meu Dia com Jesus", sub="52 lições semanais para 2027",
  idade="Infantil 5 e Fundamental 1", emoji="📖", bg="#2c2a4a", bg2="#1d1b35", acc="#f2846f", acc2="#ffd9a8", ink="#ffffff", card="#3a3760",
  chamada="Um encontro por semana com Jesus, o ano inteiro.",
  aprende=[("📖","Histórias da Bíblia","Da Criação ao Natal, contadas na linguagem da criança."),
           ("🙏","Conversar com Deus","Uma oração simples por semana para orar com as próprias palavras."),
           ("💛","Valores para a vida","Bondade, amizade, perdão, obediência e gratidão."),
           ("✏️","Fé na prática","Uma atividade por semana que leva a lição para o dia a dia."),
           ("👨‍👩‍👧","Pergunta em família","Um assunto bom para conversar em casa toda semana."),
           ("🦁","Heróis da fé","Coragem com Davi, Daniel, Josué e outros da Bíblia.")],
  ganha=["Hábito devocional","Momento em família","Segurança no amor de Deus","Coração agradecido"],
  frase="Deixem vir a mim as crianças, pois o Reino de Deus pertence aos que são semelhantes a elas.", ref="Marcos 10:14"),
 dict(slug="o-apocalipse-zumbi-comecou-na-minha-escola", titulo="O Apocalipse Zumbi Começou na Minha Escola", sub="Se serve pro zumbi, serve pra enchente.",
  idade="11 a 14 anos (6º ao 9º ano)", tipo="Livro juvenil", emoji="🧟", bg="#13201a", bg2="#0a120e", acc="#b6ff3b", acc2="#ff8a2a", ink="#f1f5ea", card="#1d3127",
  chamada="Comédia, suspense e o Manual do Davi: lições de sobrevivência que valem na vida real.",
  aprende=[("🩹","Primeiros socorros","O que fazer (e não fazer) numa picada de cobra ou escorpião."),
           ("💧","Água e fogo","Conseguir água para beber e acender fogo sem isqueiro, na chuva."),
           ("🧭","Orientação","Ler mapas, medir distância com os passos, achar o Cruzeiro do Sul."),
           ("🦂","Ciência de verdade","Bichos e plantas perigosos que existem de fato no Brasil."),
           ("🤔","Pensar antes de agir","A Lia sempre pergunta: “isso é dado ou palpite?”"),
           ("🤝","Trabalho em equipe","Ninguém sobrevive sozinho, nem no apocalipse.")],
  ganha=["Gosto pela leitura","Calma na emergência","Raciocínio crítico","Coragem com responsabilidade"],
  frase="O plano A é o do manual. O plano B é o que funciona na prática."),
 dict(slug="meu-tempo-com-jesus", titulo="Meu Tempo com Jesus", sub="A história que a criança ouve, pinta e escreve.",
  tipo="Devocional com áudio", idade="52 semanas, o ano inteiro", emoji="", bg="#1f5fa8", bg2="#143f73", acc="#ffd23f", acc2="#ff8a7a", ink="#ffffff", card="#2a6cb8",
  chamada="Toda semana, a criança aponta o celular e ouve a história do versículo, contada para ela em 2 minutos.",
  aprende=[("🎧","Ouvir a Palavra","Uma narração por semana, pelo QR code, sem aplicativo nem cadastro."),
           ("📖","Um versículo por semana","Versículo repetido, versículo guardado no coração."),
           ("🎨","Pintar e escrever","Uma folha para o versículo e um desenho para colorir."),
           ("🗓️","Rotina com Deus","O mesmo caminho nas 52 semanas: olhar, ouvir, escrever."),
           ("💛","Valores para a vida","Bondade, amizade, obediência, perdão e gratidão."),
           ("🦁","Heróis da Bíblia","Histórias de coragem e fé ao longo do ano.")],
  ganha=["Hábito devocional","Versículos na memória","Atenção e escuta","Criatividade"],
  frase="Uma semana, três páginas: olhar e ouvir, escrever, pintar."),
]

TPL = open(OUT/"modelo.html", encoding="utf-8").read()
for L in LIVROS:
    cards = "".join(f'<div class="card"><div class="ic">{i}</div><div><b>{t}</b><span>{d}</span></div></div>' for i,t,d in L["aprende"])
    chips = "".join(f'<span class="chip">{g}</span>' for g in L["ganha"])
    L.setdefault("tipo","Livro infantil"); L.setdefault("ref","")
    html = TPL
    for k,v in L.items():
        if isinstance(v,str): html = html.replace("{{"+k+"}}", v)
    html = html.replace("{{cards}}", cards).replace("{{chips}}", chips)
    (OUT/f'{L["slug"]}.html').write_text(html, encoding="utf-8")
json.dump([L["slug"] for L in LIVROS], open(OUT/"lista.json","w"))
