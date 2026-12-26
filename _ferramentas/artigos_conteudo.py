# -*- coding: utf-8 -*-
"""Textos da área de artigos (pasta artigos/).

Cada artigo traz o corpo em HTML. No texto, [[chave]] vira uma citação
numerada, na ordem em que aparece, com link para a lista de referências.
[[a,b]] cita duas fontes juntas.
"""

ACESSO = "Acesso em: 26 dez. 2026."

# ---------------------------------------------------------------- referências
REFS = {
    # legislação e órgãos oficiais
    "miig_ausb": ("ALEMANHA. Governo Federal. Make it in Germany. <b>Ausbildung: Pflegefachkraft</b>. 2026.",
                  "https://www.make-it-in-germany.com/de/studium-ausbildung/ausbildung-in-deutschland/gefragte-ausbildungsberufe/pflegefachkraft"),
    "miig_visto": ("ALEMANHA. Governo Federal. Make it in Germany. <b>Visum zum Absolvieren einer Berufsausbildung</b>. 2026.",
                   "https://www.make-it-in-germany.com/de/visum-aufenthalt/arten/berufsausbildung"),
    "miig_pflege": ("ALEMANHA. Governo Federal. Make it in Germany. <b>Pflegefachkräfte</b>. 2026.",
                    "https://www.make-it-in-germany.com/de/arbeiten-in-deutschland/gefragte-berufe/pflegefachkraefte"),
    "miig_niveis": ("ALEMANHA. Governo Federal. Make it in Germany. <b>Deutschkenntnisse</b>. 2026.",
                    "https://www.make-it-in-germany.com/de/leben-in-deutschland/deutsch-lernen/deutschkenntnisse/print"),
    "aufenthg16a": ("ALEMANHA. <b>Aufenthaltsgesetz (AufenthG)</b>, § 16a: Berufsausbildung; berufliche Weiterbildung.",
                    "https://www.gesetze-im-internet.de/aufenthg_2004/__16a.html"),
    "aufenthg2": ("ALEMANHA. <b>Aufenthaltsgesetz (AufenthG)</b>, § 2, parágrafo 11: definição de conhecimentos suficientes de alemão.",
                  "https://www.gesetze-im-internet.de/aufenthg_2004/__2.html"),
    "pflbg2": ("ALEMANHA. <b>Pflegeberufegesetz (PflBG)</b>, § 2: requisitos para usar o título profissional.",
               "https://www.gesetze-im-internet.de/pflbg/__2.html"),
    "pflbg11": ("ALEMANHA. <b>Pflegeberufegesetz (PflBG)</b>, § 11: requisitos de acesso à formação.",
                "https://www.gesetze-im-internet.de/pflbg/__11.html"),
    "pflbg40": ("ALEMANHA. <b>Pflegeberufegesetz (PflBG)</b>, § 40: equivalência de formações feitas no exterior.",
                "https://www.gesetze-im-internet.de/pflbg/__40.html"),
    "baviera": ("BAVIERA. Landesamt für Pflege. <b>Merkblatt Sprachnachweis</b>. Versão de 10 jun. 2025.",
                "https://www.lfp.bayern.de/anerkennungsverfahren/merkblaetter/Merkblatt_Sprachnachweis.pdf"),
    "hessen": ("HESSEN. Landesamt für Gesundheit und Pflege. <b>Merkblatt Deutschkenntnisse</b>. Versão de 24 jul. 2024.",
               "https://hlfgp.hessen.de/sites/hlfgp.hessen.de/files/2024-11/pflegefachberuf_merkblatt_deutschkenntnisse_202407.pdf"),
    "bw": ("BADEN-WÜRTTEMBERG. Regierungspräsidien. <b>FAQ Pflege- und Gesundheitsfachberufe: Sprachkenntnisse</b>.",
           "https://rp.baden-wuerttemberg.de/themen/bildung/ausbildung/seiten/faq-pflege-gesundheitsfachberufe/sprachkenntnisse/"),
    "berlim": ("BERLIM. Senatsverwaltung für Wissenschaft, Gesundheit und Pflege. <b>Berlin führt Fachsprachenprüfung Pflege B2 ein</b>. 19 jun. 2024.",
               "https://www.berlin.de/sen/wgp/presse/2024/pressemitteilung.1458029.php"),
    "bibb": ("BUNDESINSTITUT FÜR BERUFSBILDUNG (BIBB). <b>Factsheet Ausbildungsvergütung Pflege 2027</b>. 2026.",
             "https://www.bibb.de/dokumente/pdf/AB26_BIBB_Factsheet_Ausbildungsverguetung_Pflege_2027.pdf"),
    "bmg_assist": ("ALEMANHA. Bundesministerium für Gesundheit. <b>Bundestag verabschiedet Gesetz zur Einführung eines neuen Berufsbildes Pflegefachassistenz</b>. 9 out. 2025.",
                   "https://www.bundesgesundheitsministerium.de/ministerium/meldungen/bundestag-verabschiedet-gesetz-zur-einfuehrung-eines-neuen-berufsbildes-pflegefachassistenz-pm-09-10-2025"),
    "cofen23": ("CONSELHO FEDERAL DE ENFERMAGEM (COFEN). <b>Ministro do Trabalho da Alemanha, Hubertus Heil, é recebido pelo Cofen</b>. 5 jun. 2023.",
                "https://cofen.gov.br/?p=109090"),
    "cofen24": ("CONSELHO FEDERAL DE ENFERMAGEM (COFEN). <b>Enfermeiros são selecionados para trabalhar na Alemanha</b>. 20 fev. 2024.",
                "https://cofen.gov.br/?p=121554"),
    "apal": ("ALEMANHA. Bundesagentur für Arbeit. <b>APAL: formação na área de saúde</b>.",
             "https://www.arbeitsagentur.de/vor-ort/zav/projects-programs/health-and-care/apal/gesundheit"),
    # tempo de estudo
    "goethe_uk": ("GOETHE-INSTITUT LONDON. <b>Frequently asked questions</b>: duração estimada por nível.",
                  "https://www.goethe.de/ins/gb/en/sta/lon/kur/faq.html"),
    "goethe_b1": ("GOETHE-INSTITUT. <b>Goethe-Zertifikat B1: Weitere Informationen</b>.",
                  "https://www.goethe.de/ins/uy/de/m/spr/prf/gzb1/inf.html"),
    "goethe_sp": ("GOETHE-INSTITUT SÃO PAULO. <b>Perguntas frequentes sobre os cursos</b>: carga horária por nível.",
                  "https://www.goethe.de/ins/br/pt/sta/sap/dku/faq.html"),
    "bamf": ("ALEMANHA. Bundesamt für Migration und Flüchtlinge (BAMF). <b>The content and stages of the procedure</b>: curso de integração.",
             "https://www.bamf.de/EN/Themen/Integration/ZugewanderteTeilnehmende/Integrationskurse/InhaltAblauf/inhaltablauf-node.html"),
    "mediendienst": ("MEDIENDIENST INTEGRATION. <b>Erfolgsquote bei Integrationskursen</b>. Dados do BAMF para 2025.",
                     "https://mediendienst-integration.de/bildung/sprache/erfolgsquote-bei-integrationskursen/"),
    "schepens": ("SCHEPENS, J.; VAN HOUT, R.; JAEGER, T. F. Big data suggest strong constraints of linguistic similarity on adult language learning. <b>Cognition</b>, v. 194, 104056, 2020.",
                 "https://www.sas.rochester.edu/cls/assets/pdf/schepens-van-hout-jaeger-2020-big-data-suggest-strong-constraints-of-linguistic-similarity-on-adult-language-learning.pdf"),
    "loewen": ("LOEWEN, S.; ISBELL, D. R.; SPORN, Z. The effectiveness of app-based language instruction for developing receptive linguistic knowledge and oral communicative ability. <b>Foreign Language Annals</b>, v. 53, n. 2, p. 209-233, 2020.",
               "https://doi.org/10.1111/flan.12454"),
    "loewen_msu": ("MICHIGAN STATE UNIVERSITY. <b>Comunicado sobre o estudo de Loewen, Isbell e Sporn</b>. EurekAlert!, 2020.",
                   "https://www.eurekalert.org/news-releases/513315"),
    # memória
    "karpicke": ("KARPICKE, J. D.; ROEDIGER, H. L. The critical importance of retrieval for learning. <b>Science</b>, v. 319, n. 5865, p. 966-968, 2008.",
                 "https://doi.org/10.1126/science.1152408"),
    "karpicke_sup": ("KARPICKE, J. D.; ROEDIGER, H. L. <b>Supporting material</b>: método do estudo de 2008. Purdue University.",
                     "https://learninglab.psych.purdue.edu/downloads/2008/2008_Karpicke_Roediger_ScienceSupportingMaterial.pdf"),
    "purdue": ("PURDUE UNIVERSITY. <b>Comunicado sobre o estudo de Karpicke e Roediger</b>. 14 fev. 2008.",
               "https://www.purdue.edu/uns/x/2008a/080214KarpickeTest.html"),
    "kim": ("KIM, S. K.; WEBB, S. The effects of spaced practice on second language learning: a meta-analysis. <b>Language Learning</b>, v. 72, n. 1, p. 269-319, 2022.",
            "https://doi.org/10.1111/lang.12479"),
    "cepeda": ("CEPEDA, N. J. et al. Spacing effects in learning: a temporal ridgeline of optimal retention. <b>Psychological Science</b>, v. 19, n. 11, p. 1095-1102, 2008.",
               "https://doi.org/10.1111/j.1467-9280.2008.02209.x"),
    "murre": ("MURRE, J. M. J.; DROS, J. Replication and analysis of Ebbinghaus' forgetting curve. <b>PLoS ONE</b>, v. 10, n. 7, e0120644, 2015.",
              "https://doi.org/10.1371/journal.pone.0120644"),
    "webb": ("WEBB, S.; YANAGISAWA, A.; UCHIHARA, T. How effective are intentional vocabulary-learning activities? A meta-analysis. <b>The Modern Language Journal</b>, v. 104, n. 4, p. 715-738, 2020.",
             "https://doi.org/10.1111/modl.12671"),
    "arnon": ("ARNON, I.; RAMSCAR, M. Granularity and the acquisition of grammatical gender: how order-of-acquisition affects what gets learned. <b>Cognition</b>, v. 122, n. 3, p. 292-305, 2012.",
              "https://cris.huji.ac.il/en/publications/granularity-and-the-acquisition-of-grammatical-gender-how-order-o/"),
    "lei": ("LEI, Y.; REYNOLDS, B. L. Learning English vocabulary from word cards: a research synthesis. <b>Frontiers in Psychology</b>, v. 13, 984211, 2022.",
            "https://doi.org/10.3389/fpsyg.2022.984211"),
}

# ---------------------------------------------------------------- artigo 1
ENFERMAGEM = {
    "slug": "alemao-b1-enfermagem-alemanha",
    "ct": "artigo_enfermagem",
    "titulo": "Alemão B1 para enfermagem na Alemanha: quando basta e quando é preciso o B2",
    "title": "Alemão B1 para enfermagem na Alemanha: basta ou precisa de B2?",
    "desc": "O B1 costuma abrir a porta da formação em enfermagem na Alemanha. Para reconhecer o diploma de enfermeiro, a exigência é B2. Veja as regras, por caminho, com fontes oficiais.",
    "chamada": "O nível pedido na formação paga e no reconhecimento do diploma, com as regras de quatro estados alemães.",
    "palavras": ["enfermagem na Alemanha", "alemão B1", "alemão B2", "Ausbildung", "reconhecimento de diploma"],
    "resumo": """
<p><strong>Objetivo:</strong> identificar o nível de alemão exigido de brasileiros que querem trabalhar com enfermagem na Alemanha. <strong>Método:</strong> revisão narrativa de leis, páginas oficiais do governo alemão, orientações de quatro estados e publicações do Cofen, consultadas em dezembro de 2026. <strong>Resultados:</strong> a resposta depende do caminho. Para o visto de formação profissional (<i>Ausbildung</i>), a regra geral é o B1, e a formação em enfermagem pede B1 ou B2 conforme o estado. Para ter o diploma brasileiro reconhecido, o portal oficial indica no mínimo B2, o que também aparece nas regras da Baviera, de Hessen, de Baden-Württemberg e de Berlim. <strong>Conclusão:</strong> o B1 pode bastar para começar, mas quem quer atuar como enfermeiro com diploma reconhecido deve planejar o estudo até o B2.</p>""",
    "corpo": """
<h2>1. Introdução</h2>
<p>Quem pesquisa enfermagem na Alemanha encontra duas respostas diferentes: “precisa de B1” e “precisa de B2”. As duas podem estar certas, porque falam de situações diferentes. Uma pessoa pode ir para <strong>aprender</strong> a profissão lá, numa formação paga. Outra já é enfermeira no Brasil e quer <strong>reconhecer o diploma</strong>.</p>
<p>B1 e B2 são níveis do Quadro Europeu Comum de Referência, a escala que vai do A1 (iniciante) ao C2. Este artigo responde a uma pergunta: em que etapa de cada caminho o B1 é aceito, e em que etapa passa a ser exigido o B2?</p>

<h2>2. Método</h2>
<p>Esta é uma revisão narrativa, isto é, uma leitura organizada de fontes já publicadas. Não fizemos entrevistas nem coletamos dados próprios. Em dezembro de 2026, consultamos a lei alemã de residência (AufenthG), a lei das profissões de enfermagem (PflBG), o portal oficial Make it in Germany, as orientações de Baviera, Hessen, Baden-Württemberg e Berlim e as notícias do Conselho Federal de Enfermagem (Cofen).</p>
<p>Demos preferência a leis e órgãos públicos. Os quatro estados servem de exemplo: a Alemanha tem 16, e não verificamos todos.</p>

<h2>3. Resultados</h2>
<h3>3.1 Fazer a formação em enfermagem na Alemanha</h3>
<p>A formação de <i>Pflegefachkraft</i> dura três anos em tempo integral e termina com uma prova do Estado. O portal oficial informa que o nível pedido é <strong>B1 ou B2, conforme o estado</strong> [[miig_ausb]].</p>
<p>No visto, a lei pede conhecimentos “suficientes” de alemão [[aufenthg16a]], expressão que ela mesma define como B1 [[aufenthg2]]. Há duas exceções: quando a instituição de ensino já verificou o seu alemão, ou quando ele será adquirido num curso preparatório [[aufenthg16a,miig_visto]].</p>
<p>O idioma não é o único requisito. A lei pede, em geral, o equivalente ao <i>mittlerer Schulabschluss</i> alemão ou outra formação escolar geral de dez anos concluída com êxito [[pflbg11]]. O estudo feito no Brasil precisa ser avaliado para essa finalidade.</p>
<p>Durante a formação, há remuneração. Segundo o BIBB, a média nacional em 2025 foi de 1.424 euros brutos por mês no primeiro ano, 1.510 no segundo e 1.618 no terceiro [[bibb]]. São médias antes dos descontos, e o valor que vale é o do contrato.</p>

<h3>3.2 Reconhecer o diploma brasileiro de enfermagem</h3>
<p>Quem já é enfermeiro precisa ter o diploma reconhecido para exercer a profissão com o título alemão. Para o reconhecimento, o portal oficial indica <strong>no mínimo B2</strong> [[miig_pflege]]. A lei federal fala apenas em conhecimentos de alemão necessários para o exercício da profissão [[pflbg2]], e são os órgãos estaduais que detalham a comprovação:</p>
<ul>
<li><strong>Baviera:</strong> certificado B2. Na versão de junho de 2025, não era preciso fazer uma prova separada de linguagem profissional. O certificado é pedido antes da emissão da licença [[baviera]].</li>
<li><strong>Hessen:</strong> B2, com uma lista fechada de certificados aceitos, entre eles Goethe, telc, ÖSD, TestDaF e ECL [[hessen]].</li>
<li><strong>Baden-Württemberg:</strong> B2 geral ou B2 Pflege, de uma instituição que seja membro pleno da associação ALTE [[bw]].</li>
<li><strong>Berlim:</strong> criou em 2024 uma prova de linguagem profissional B2 para a enfermagem. Na época, outros certificados B2 continuavam aceitos até nova decisão [[berlim]].</li>
</ul>
<p>O alemão é só uma parte do processo. Se a formação brasileira tiver diferenças essenciais em relação à alemã, a pessoa escolhe entre uma prova de conhecimentos e um curso de adaptação, que pode durar até três anos [[pflbg40]].</p>

<h3>3.3 Entrar no país antes do reconhecimento</h3>
<p>O nível para o visto pode ser menor que o nível para a licença profissional. O visto para reconhecimento de qualificação e a chamada parceria de reconhecimento pedem, no mínimo, <strong>A2</strong> [[miig_niveis]]. A parceria também exige contrato de trabalho e uma formação reconhecida pelo Estado no país de origem, com duração mínima de dois anos [[miig_pflege]]. Nos dois casos, o B2 continua necessário para concluir o reconhecimento.</p>

<h3>3.4 Programas voltados a brasileiros</h3>
<p>O acordo entre o Cofen e a Agência Federal de Emprego da Alemanha, assinado em 2022, previa estudo de alemão até o <strong>B1</strong>, seguido de prova. Depois da seleção, os profissionais começavam como assistentes, até obter o reconhecimento [[cofen23]]. Em fevereiro de 2024, o Cofen noticiou a seleção de 119 profissionais [[cofen24]]. Não encontramos confirmação de inscrições abertas em dezembro de 2026.</p>
<p>Para estudantes, existe o projeto APAL, que inclui o Brasil e a área de enfermagem. Ele é voltado a alunos de escolas parceiras do ensino de alemão e pede B1 ou B2 antes da viagem, conforme a profissão [[apal]].</p>

<table class="stack">
<caption>Tabela 1. Nível de alemão por caminho (consulta em dezembro de 2026)</caption>
<thead><tr><th>Caminho</th><th>Para quem</th><th>Nível</th></tr></thead>
<tbody>
<tr><td>Formação em enfermagem, 3 anos</td><td>Quem vai aprender a profissão</td><td><strong>B1 ou B2</strong>, conforme o estado [[miig_ausb]]</td></tr>
<tr><td>Visto de formação profissional</td><td>Quem tem vaga de formação</td><td><strong>B1</strong> como regra, com exceções [[miig_visto]]</td></tr>
<tr><td>Visto para reconhecimento ou parceria</td><td>Quem já tem diploma e ainda não o reconheceu</td><td><strong>A2</strong> no mínimo [[miig_niveis]]</td></tr>
<tr><td>Reconhecimento do diploma</td><td>Quem quer atuar como enfermeiro</td><td><strong>B2</strong> no mínimo [[miig_pflege]]</td></tr>
</tbody>
</table>

<h2>4. Discussão</h2>
<p>Os resultados explicam a confusão: o B1 aparece na <strong>entrada</strong>, e o B2 aparece na <strong>licença profissional</strong>. Quem lê só “enfermagem com B1” pode descobrir tarde que ainda falta uma etapa.</p>
<p>O tipo de prova ajuda a entender a exigência. A avaliação criada em Berlim simula situações do trabalho, como conversar com a pessoa atendida e escrever um relatório de cuidados [[berlim]]. Compare dois exemplos nossos:</p>
<ul>
<li>Pergunta simples ao paciente: <i lang="de">Haben Sie Schmerzen? Wo tut es weh?</i> (Está com dor? Onde dói?)</li>
<li>Registro para a equipe: <i lang="de">Die Patientin klagt seit heute Morgen über Schwindel. Der Blutdruck wurde um 8 Uhr kontrolliert.</i> (A paciente se queixa de tontura desde hoje de manhã. A pressão foi verificada às 8h.)</li>
</ul>
<p>A segunda situação exige vocabulário técnico, voz passiva e precisão. Um erro pode mudar o entendimento de outro profissional.</p>

<h3>4.1 O que fazer na prática</h3>
<ol>
<li><strong>Defina o caminho:</strong> aprender a profissão lá ou reconhecer o diploma.</li>
<li><strong>Escolha o estado</strong> e leia a orientação do órgão responsável, principalmente a lista de certificados aceitos.</li>
<li><strong>Só então escolha a prova.</strong> Um certificado aceito num estado pode não constar na lista de outro.</li>
<li><strong>Planeje até o B2</strong> se o objetivo for a licença, mesmo que o visto ou o programa peça menos.</li>
</ol>

<h3>4.2 Uma mudança a acompanhar em 2027</h3>
<p>Em 1º de janeiro de 2027 começa a formação nacional de assistente de enfermagem (<i>Pflegefachassistenz</i>), em geral de 18 meses e com remuneração [[bmg_assist]]. É outra profissão, com menos atribuições que a de enfermeiro. Nas fontes consultadas, não encontramos um nível de alemão específico para ela.</p>

<h3>4.3 Limitações</h3>
<p>Verificamos quatro dos 16 estados, e algumas orientações são de 2024 e 2025. As regras e os programas podem mudar. Este texto não é orientação jurídica. Atender ao nível de alemão também não garante vaga, visto ou reconhecimento, que dependem de outros critérios.</p>

<h2>5. Conclusão</h2>
<p>O B1 costuma ser o ponto de partida para a formação em enfermagem na Alemanha, embora alguns estados peçam B2. Para reconhecer o diploma brasileiro, as fontes oficiais consultadas apontam para o B2. O caminho mais seguro é confirmar a regra do estado escolhido antes de pagar por uma prova.</p>""",
    "app": """<p>O Alemão Offline leva do A1 ao C1 com explicações em português e traz 8 simulados no formato da prova B2. Ele ajuda a construir o idioma, mas não substitui o certificado oficial nem um curso de linguagem para enfermagem.</p>""",
}

# ---------------------------------------------------------------- artigo 2
HORAS = {
    "slug": "quanto-tempo-para-aprender-alemao-b1-b2",
    "ct": "artigo_horas",
    "titulo": "Quanto tempo leva para aprender alemão até o B1 e o B2: horas de estudo e calendário",
    "title": "Quanto tempo leva para aprender alemão até o B1 e o B2?",
    "desc": "O Goethe-Institut estima de 260 a 490 horas até o B1 e de 450 a 600 até o B2. Veja quantos meses isso dá com 15, 30, 60 ou 90 minutos por dia, com fontes.",
    "chamada": "As estimativas em horas, convertidas em meses para quem estuda 15, 30, 60 ou 90 minutos por dia.",
    "palavras": ["quanto tempo para aprender alemão", "horas de estudo", "alemão B1", "alemão B2", "plano de estudo"],
    "resumo": """
<p><strong>Objetivo:</strong> estimar quanto tempo um brasileiro precisa para chegar ao B1 e ao B2 em alemão. <strong>Método:</strong> revisão narrativa de cargas horárias do Goethe-Institut e do curso de integração do governo alemão e de estudos sobre aprendizagem de idiomas, com conversão das horas em meses. <strong>Resultados:</strong> o Goethe-Institut estima de 260 a 490 horas de ensino até o B1 e de 450 a 600 até o B2, desde o zero. Com 60 minutos por dia, isso equivale a cerca de 9 a 16 meses até o B1 e de 15 a 20 meses até o B2. Com 15 minutos por dia, são anos. <strong>Conclusão:</strong> prazos como “B1 em três meses” só combinam com essas estimativas para quem estuda cerca de três horas ou mais, todos os dias.</p>""",
    "corpo": """
<h2>1. Introdução</h2>
<p>“Em quanto tempo eu falo alemão?” é uma pergunta sem resposta única, mas não sem resposta. Escolas e governos precisam planejar cursos e, por isso, publicam estimativas de carga horária por nível.</p>
<p>O problema é que elas costumam aparecer em <strong>horas-aula</strong>, e quem estuda em casa pensa em <strong>minutos por dia</strong>. Este artigo faz essa conversão e mostra o que ela significa para quem tem trabalho, família e pouco tempo.</p>

<h2>2. Método</h2>
<p>Fizemos uma revisão narrativa, sem coleta de dados próprios. Consultamos as estimativas do Goethe-Institut, a carga do curso de integração alemão e os resultados da sua prova final. Para discutir por que o tempo varia, usamos dois estudos: um sobre a influência da língua materna e outro sobre estudo por aplicativo.</p>
<p>A conversão usa a conta <strong>horas ÷ horas por dia ÷ 30,4 dias por mês</strong>, supondo estudo todos os dias, sem pausas. Os meses foram arredondados. Uma hora-aula do Goethe-Institut tem 45 minutos, e já fizemos essa conversão.</p>

<h2>3. Resultados</h2>
<h3>3.1 Quantas horas cada nível pede</h3>
<p>O Goethe-Institut de Londres publica faixas acumuladas, contadas desde o zero. São 260 a 490 horas até o B1 e 450 a 600 até o B2 [[goethe_uk]]. A página da prova B1 indica a mesma faixa em outra unidade: de 350 a 650 aulas de 45 minutos [[goethe_b1]].</p>

<figure>
<figcaption>Figura 1. Horas de ensino estimadas, do zero até cada nível</figcaption>
<div class="faixas" role="img" aria-label="A1: 60 a 150 horas. A2: 150 a 260. B1: 260 a 490. B2: 450 a 600. C1: 600 a 750.">
<div><b>A1</b><span><i style="left:8%;width:12%"></i></span><em>60–150 h</em></div>
<div><b>A2</b><span><i style="left:20%;width:14.7%"></i></span><em>150–260 h</em></div>
<div><b>B1</b><span><i class="dest" style="left:34.7%;width:30.6%"></i></span><em>260–490 h</em></div>
<div><b>B2</b><span><i class="dest" style="left:60%;width:20%"></i></span><em>450–600 h</em></div>
<div><b>C1</b><span><i style="left:80%;width:20%"></i></span><em>600–750 h</em></div>
</div>
<p class="nota">Elaboração própria com dados do Goethe-Institut [[goethe_uk]]. Horas de 60 minutos.</p>
</figure>

<p>No Brasil, os cursos do Goethe-Institut São Paulo somam 448 horas-aula do A1 ao B1 e 704 até o fim do B2 [[goethe_sp]]. Em horas de relógio, são <strong>336</strong> e <strong>528</strong>, dentro das faixas acima. Essa conta inclui as aulas, mas não o estudo em casa.</p>

<h3>3.2 De horas para meses</h3>
<table class="nums">
<caption>Tabela 1. Meses até cada nível, por tempo diário de estudo</caption>
<thead><tr><th>Por dia</th><th>Até o B1</th><th>Até o B2</th></tr></thead>
<tbody>
<tr><td>15 min</td><td>34 a 64 meses</td><td>59 a 79 meses</td></tr>
<tr><td>30 min</td><td>17 a 32 meses</td><td>30 a 39 meses</td></tr>
<tr><td><strong>60 min</strong></td><td><strong>9 a 16 meses</strong></td><td><strong>15 a 20 meses</strong></td></tr>
<tr><td>90 min</td><td>6 a 11 meses</td><td>10 a 13 meses</td></tr>
</tbody>
</table>
<p class="nota">Cálculo nosso, a partir das faixas do Goethe-Institut [[goethe_uk]]. É uma projeção, não uma medição com alunos.</p>

<h3>3.3 O que acontece num curso real</h3>
<p>O curso geral de integração da Alemanha tem 600 aulas de idioma, mais 100 de orientação sobre o país [[bamf]]. Em 2025, cerca de 319 mil pessoas fizeram a prova final. Aproximadamente <strong>55% atingiram o B1</strong> e 32,2% ficaram no A2 [[mediendienst]].</p>
<p>Esse grupo é muito variado em escolaridade, idade e condições de vida, e não representa um brasileiro que estuda por conta própria. Mesmo assim, o dado mostra que cumprir a carga horária não garante o nível.</p>

<h2>4. Discussão</h2>
<h3>4.1 Por que o tempo varia tanto</h3>
<p>O próprio Goethe-Institut trata os números como orientação geral, que depende de fatores individuais [[goethe_uk]]. Um deles é a língua de partida. Um estudo com 48.219 adultos que aprendiam holandês, língua próxima do alemão, encontrou que a língua materna explicava de 9% a 22% da variação na nota da prova oral. Quanto mais parecidas as línguas, melhor o resultado [[schepens]].</p>
<p>O português é mais distante do alemão do que o holandês ou o inglês. Por isso, é prudente planejar com o <strong>meio ou o topo</strong> da faixa. Essa recomendação é nossa: não encontramos uma estimativa oficial de horas só para falantes de português. Quem já sabe inglês pode ter alguma vantagem no vocabulário.</p>

<h3>4.2 Estudar por aplicativo conta?</h3>
<p>Conta, com limites. Num estudo com um aplicativo de espanhol, 54 pessoas concluíram 12 semanas de uso. O tempo de estudo foi o fator que melhor previu o avanço em gramática, vocabulário e comunicação oral [[loewen]]. Entre quem estudou ao menos 15 horas, 75% subiram um subnível ou mais na avaliação oral. Porém, 36% dos inscritos desistiram [[loewen_msu]].</p>
<p>O estudo foi com espanhol, durou pouco e não chegou ao B1. Ele apoia uma ideia simples: o tempo realmente estudado importa mais que o tempo com o aplicativo instalado. Para falar com segurança, inclua conversa com outras pessoas.</p>

<h3>4.3 Como montar um prazo realista</h3>
<ol>
<li><strong>Conte só o tempo que você consegue repetir.</strong> Trinta minutos em cinco dias da semana dão 2h30, não 3h30.</li>
<li><strong>Use 375 horas como referência para o B1</strong> (o meio da faixa) e divida pelas suas horas semanais. Com 5 horas por semana, são 75 semanas, ou cerca de um ano e cinco meses.</li>
<li><strong>Reserve uma folga</strong> para férias, doença e revisão antes da prova.</li>
<li><strong>Reavalie a cada nível.</strong> O seu ritmo no A1 diz mais sobre você do que qualquer média.</li>
</ol>

<h3>4.4 Limitações</h3>
<p>As faixas foram pensadas para horas de ensino, e a hora de estudo individual pode render mais ou menos. A tabela supõe estudo diário sem interrupção, o que raramente acontece por mais de um ano. As fontes também não separam resultados de brasileiros.</p>

<h2>5. Conclusão</h2>
<p>Para a maioria das pessoas que estudam cerca de uma hora por dia, é razoável planejar de <strong>9 a 16 meses até o B1</strong> e de <strong>15 a 20 meses até o B2</strong>. Quinze minutos por dia ajudam a criar o hábito e a não esquecer, mas, sozinhos, levam anos até esses níveis. Se houver uma data de prova ou de viagem, comece a conta por ela.</p>""",
    "app": """<p>No Alemão Offline, as aulas são curtas, seguem a ordem do A1 ao C1 e funcionam sem internet. Assim, dá para somar minutos no ônibus ou no intervalo. O app não promete um prazo: quem define o ritmo é o seu tempo de estudo.</p>""",
}

# ---------------------------------------------------------------- artigo 3
MEMORIA = {
    "slug": "como-memorizar-vocabulario-em-alemao",
    "ct": "artigo_memoria",
    "titulo": "Como memorizar vocabulário em alemão: o que os estudos mostram sobre revisão espaçada e der, die, das",
    "title": "Como memorizar vocabulário em alemão (e der, die, das)",
    "desc": "Tentar lembrar, revisar em dias separados e aprender o substantivo já com o artigo: o que os estudos mostram sobre memorizar palavras em alemão, com um plano prático.",
    "chamada": "Três técnicas com apoio de pesquisa e um plano de revisão para começar hoje.",
    "palavras": ["memorizar vocabulário em alemão", "revisão espaçada", "der die das", "flashcards", "memória"],
    "resumo": """
<p><strong>Objetivo:</strong> reunir o que a pesquisa mostra sobre como guardar palavras de outra língua e aplicar isso ao alemão. <strong>Método:</strong> revisão narrativa de sete estudos, entre eles duas meta-análises e uma síntese de pesquisas. <strong>Resultados:</strong> tentar lembrar a palavra funciona melhor do que relê-la; espaçar as revisões ajuda, sobretudo quando se mede a memória depois de algum tempo; e, num experimento com adultos, ouvir primeiro o substantivo junto com o artigo ajudou a aprender os dois. <strong>Conclusão:</strong> estudar <i lang="de">der Tisch</i>, e não só <i lang="de">Tisch</i>, testar-se e voltar à palavra em dias diferentes é um plano simples e apoiado por evidências, embora poucos desses estudos tratem do alemão.</p>""",
    "corpo": """
<h2>1. Introdução</h2>
<p>Você estuda vinte palavras no domingo e, na quarta, lembra de cinco. Isso não é falta de talento. Esquecer é o comportamento normal da memória, e a maneira de estudar muda quanto sobra.</p>
<p>No alemão há uma dificuldade a mais para quem fala português: cada substantivo tem um de três gêneros, marcado por <i lang="de">der</i>, <i lang="de">die</i> ou <i lang="de">das</i>, que muitas vezes não coincide com o nosso. “A mesa” é <i lang="de">der Tisch</i>, masculino. “A menina” é <i lang="de">das Mädchen</i>, neutro. Este artigo pergunta: que técnicas têm apoio em pesquisa, e como usá-las com o alemão?</p>

<h2>2. Método</h2>
<p>Fizemos uma revisão narrativa, sem experimento próprio. Selecionamos estudos sobre esquecimento, prática de lembrar, revisão espaçada, cartões de vocabulário e gênero gramatical. Demos preferência a meta-análises, que combinam os resultados de vários estudos.</p>
<p>De parte dos artigos, tivemos acesso apenas ao resumo e a materiais publicados pelas universidades. Por isso, relatamos só os resultados que aparecem nessas fontes.</p>

<h2>3. Resultados</h2>
<h3>3.1 O esquecimento começa logo</h3>
<p>Em 2015, pesquisadores repetiram o experimento clássico de Ebbinghaus, em que uma pessoa decora sílabas sem sentido e as reaprende depois de um intervalo. A “economia”, ou seja, o esforço poupado ao reaprender, caiu de cerca de 47% após 20 minutos para 32% após um dia e 4% após 31 dias [[murre]].</p>
<p>O estudo teve um só participante e usou sílabas sem significado. Os números não valem como previsão para palavras reais, mas a forma da curva repetiu a do experimento original: a perda é rápida no começo e mais lenta depois.</p>

<h3>3.2 Tentar lembrar vale mais que reler</h3>
<p>Num experimento publicado na revista <i>Science</i>, 40 universitários estudaram 40 pares de palavras em suaíli e inglês [[karpicke_sup]]. Uma semana depois, quem havia continuado a <strong>se testar</strong> lembrava cerca de 80%. Quem parou de se testar depois do primeiro acerto lembrava 36% ou 33% [[purdue]]. Continuar relendo as palavras já aprendidas não trouxe ganho, e os estudantes não previram bem o próprio resultado [[karpicke]].</p>

<figure>
<figcaption>Figura 1. Palavras lembradas uma semana depois</figcaption>
<div class="barras" role="img" aria-label="Continuou a se testar: cerca de 80%. Parou de se testar, mas continuou a reler: 36%. Parou de testar e de reler: 33%.">
<div><b>Continuou a se testar</b><span><i class="dest" style="width:80%"></i></span><em>≈ 80%</em></div>
<div><b>Parou de se testar, continuou a reler</b><span><i style="width:36%"></i></span><em>36%</em></div>
<div><b>Parou de se testar e de reler</b><span><i style="width:33%"></i></span><em>33%</em></div>
</div>
<p class="nota">Elaboração própria com dados de Karpicke e Roediger [[karpicke,purdue]]. Os cerca de 80% valem para os dois grupos que continuaram a se testar.</p>
</figure>

<h3>3.3 Revisar em dias separados</h3>
<p>Uma meta-análise de 48 experimentos, com 3.411 participantes, encontrou efeito de médio a grande da prática espaçada na aprendizagem de segunda língua. No teste imediato, intervalos curtos e longos empataram. No teste feito mais tarde, os <strong>intervalos maiores</strong> foram melhores. Aumentar os intervalos aos poucos ou mantê-los iguais deu resultados equivalentes [[kim]].</p>
<p>Qual é o intervalo ideal? Depende de quando você precisa lembrar. Num estudo com mais de 1.350 pessoas, o melhor intervalo foi de 20% a 40% do prazo quando o teste seria em uma semana, e de 5% a 10% quando seria em um ano [[cepeda]]. Na prática, isso dá de 1 a 3 dias no primeiro caso e de 18 a 37 dias no segundo.</p>

<h3>3.4 Aprender o substantivo com o artigo</h3>
<p>Num experimento com uma língua artificial, adultos que ouviram primeiro os substantivos em contexto, com os artigos, aprenderam melhor <strong>os dois</strong> do que aqueles que ouviram primeiro os substantivos isolados [[arnon]].</p>
<p>O estudo não usou o alemão, mas a situação é parecida. Quem decora <i lang="de">Tisch</i> sozinho e deixa o <i lang="de">der</i> para depois pode dificultar a ligação entre os dois.</p>

<h3>3.5 Cartões ajudam, mas não garantem</h3>
<p>Outra meta-análise reuniu 22 estudos sobre cartões, listas, escrita e exercícios de completar. No teste imediato, os participantes lembravam, em média, 60,1% dos significados. No teste posterior, 39,4%. Quando era preciso produzir a palavra na língua estrangeira, a média posterior foi de 25,1% [[webb]].</p>
<p>Ou seja: reconhecer uma palavra é mais fácil do que dizê-la, e uma única rodada de estudo costuma ser pouco.</p>

<h2>4. Discussão</h2>
<p>Os resultados apontam para a mesma direção: lembrar com esforço, várias vezes, em dias diferentes. Reler a lista dá sensação de domínio, mas essa sensação engana.</p>
<p>Há também resultados menos favoráveis. Uma síntese de 32 estudos sobre cartões de vocabulário encontrou efeitos maiores com mais frequência no estudo concentrado do que no espaçado. Só três dos estudos usaram prática concentrada, e apenas um quarto mediu a memória depois de algum tempo [[lei]]. Isso limita a comparação, mas mostra que o tema não está encerrado.</p>

<h3>4.1 Um plano para o alemão</h3>
<p>Este plano é uma sugestão nossa, inspirada nos estudos. A sequência exata de dias não foi testada por eles.</p>
<table class="stack">
<caption>Tabela 1. Sugestão de revisão para 10 palavras novas</caption>
<thead><tr><th>Quando</th><th>O que fazer</th></tr></thead>
<tbody>
<tr><td>Dia 1</td><td>Ouça e repita cada palavra com o artigo e numa frase: <i lang="de">der Tisch</i>, <i lang="de">Der Tisch ist neu.</i></td></tr>
<tr><td>Dia 2</td><td>Olhe só o português e tente dizer o alemão, com artigo. Depois, confira.</td></tr>
<tr><td>Dia 4</td><td>Repita o teste. O que errar volta no dia seguinte.</td></tr>
<tr><td>Dia 8</td><td>Escreva uma frase nova com cada palavra, sem consultar.</td></tr>
<tr><td>Dias 20 e 45</td><td>Teste rápido, para manter.</td></tr>
</tbody>
</table>
<ul>
<li><strong>Errou o artigo? Conte como erro.</strong> <i lang="de">Die Tisch</i> ainda não é uma palavra aprendida.</li>
<li><strong>Aproveite as terminações que ajudam.</strong> Substantivos em <i>-ung</i>, <i>-heit</i> e <i>-keit</i> são femininos (<i lang="de">die Wohnung</i>). Os diminutivos em <i>-chen</i> são neutros (<i lang="de">das Mädchen</i>).</li>
<li><strong>Prefira poucas palavras novas por dia.</strong> As revisões se acumulam, e um plano impossível é abandonado.</li>
</ul>

<h3>4.2 Limitações</h3>
<p>Os estudos usaram, em grande parte, universitários, listas curtas e outras línguas. Nenhum deles acompanhou brasileiros aprendendo alemão. Memorizar palavras também não basta para se comunicar: é preciso ouvir, ler e falar em situações reais.</p>

<h2>5. Conclusão</h2>
<p>Três hábitos têm bom apoio em pesquisa: <strong>tentar lembrar antes de olhar a resposta, revisar em dias separados e aprender cada substantivo com o seu artigo</strong>. Eles não eliminam o esquecimento, mas fazem o mesmo tempo de estudo render mais.</p>""",
    "app": """<p>O Alemão Offline usa a revisão espaçada: as palavras das aulas voltam em outros dias para você tentar lembrar. Há também áudio em alemão e explicações em português. Nenhum dos estudos citados avaliou o nosso app.</p>""",
}

ARTIGOS = [ENFERMAGEM, HORAS, MEMORIA]
