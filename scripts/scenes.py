"""Cenas de impressao 3D usadas para gerar as imagens dos posts.

Cada cena tem:
  - key:   identificador curto, salvo em assets/posts/.last_scene para o
           travamento de nao-repeticao entre execucoes.
  - label: nome legivel (impresso como "Cena sorteada").
  - prompt: descricao visual enviada ao modelo de imagem.
"""

_STYLE = (
    "Fotografia realista, luz natural suave e difusa, profundidade de campo rasa, "
    "cores fieis, textura de camadas de impressao visivel, composicao limpa para "
    "feed do Instagram, formato quadrado 1:1, sem texto, sem marca d'agua, "
    "sem logotipos, sem pessoas reconheciveis."
)

SCENES = [
    {
        "key": "filament_spools",
        "label": "Bobinas de filamento",
        "prompt": (
            "Varias bobinas de filamento PLA em cores diferentes (laranja, azul petroleo, "
            "cinza, verde menta, preto fosco) organizadas lado a lado em uma prateleira de "
            "madeira clara em um ateliê de impressao 3D."
        ),
    },
    {
        "key": "printer_in_action",
        "label": "Impressora em acao",
        "prompt": (
            "Impressora 3D FDM imprimindo uma peca geometrica na mesa aquecida, bico em "
            "movimento depositando filamento, pequeno brilho do plastico quente, oficina "
            "caseira desfocada ao fundo."
        ),
    },
    {
        "key": "finished_part",
        "label": "Peca finalizada",
        "prompt": (
            "Peca impressa em 3D ja finalizada e sem suportes, de formato organico e "
            "geometrico, apoiada em uma bancada de concreto claro, linhas de camada "
            "nitidas captando a luz lateral."
        ),
    },
    {
        "key": "nozzle_macro",
        "label": "Macro do bico (nozzle)",
        "prompt": (
            "Macro extrema do bico de laton de uma impressora 3D extrudando um filamento "
            "fino de plastico derretido, gotas de brilho no metal, fundo escuro e desfocado, "
            "detalhe industrial."
        ),
    },
    {
        "key": "flat_lay",
        "label": "Flat lay de impressao 3D",
        "prompt": (
            "Flat lay visto de cima: pecas impressas em 3D, uma bobina de filamento, "
            "alicate de corte, espatula e chave allen dispostos com simetria sobre fundo "
            "cinza claro, estilo editorial de maker."
        ),
    },
    {
        "key": "hand_holding_part",
        "label": "Mao segurando uma peca",
        "prompt": (
            "Mao segurando delicadamente uma peca impressa em 3D recem-retirada da mesa, "
            "camadas visiveis entre os dedos, foco na peca, oficina suavemente desfocada "
            "ao fundo, rosto fora do enquadramento."
        ),
    },
    {
        "key": "parts_on_table",
        "label": "Pecas sobre a mesa",
        "prompt": (
            "Varias pecas impressas em 3D de tamanhos e cores diferentes espalhadas sobre "
            "uma mesa de madeira, algumas em pe outras deitadas, luz de janela entrando "
            "pela lateral."
        ),
    },
    {
        "key": "bambu_a1",
        "label": "Impressora Bambu Lab A1",
        "prompt": (
            "Impressora 3D de portico aberto no estilo de uma Bambu Lab A1, corpo branco e "
            "cinza, eixo em barra horizontal, mesa texturizada, imprimindo em uma escrivaninha "
            "organizada com parede clara ao fundo."
        ),
    },
    {
        "key": "filament_into_extruder",
        "label": "Filamento entrando na extrusora",
        "prompt": (
            "Close do filamento colorido entrando pelo tubo PTFE ate a extrusora da impressora "
            "3D, engrenagem tracionando o fio, detalhe mecanico nitido, iluminacao lateral suave."
        ),
    },
    {
        "key": "first_layer",
        "label": "Primeira camada",
        "prompt": (
            "Vista rasante da primeira camada de uma impressao 3D sendo depositada sobre a "
            "mesa texturizada, linhas paralelas de plastico perfeitamente unidas, reflexo "
            "do bico na superficie."
        ),
    },
    {
        "key": "supports_building",
        "label": "Suportes sendo construidos",
        "prompt": (
            "Impressao 3D em andamento mostrando as estruturas de suporte em treliça sendo "
            "erguidas sob uma parte em balanco da peca, contraste entre suporte fino e corpo "
            "solido, detalhe tecnico."
        ),
    },
    {
        "key": "part_mid_print",
        "label": "Peca no meio da impressao",
        "prompt": (
            "Peca impressa pela metade na mesa da impressora 3D, topo aberto revelando o "
            "preenchimento em favo de mel por dentro, bico pairando logo acima da camada atual."
        ),
    },
    {
        "key": "manual_finishing",
        "label": "Acabamento manual",
        "prompt": (
            "Peca impressa em 3D sendo lixada e limpa manualmente sobre a bancada, lixa fina, "
            "estilete e po plastico ao redor, maos trabalhando em foco, atmosfera de oficina."
        ),
    },
    {
        "key": "painting_a_part",
        "label": "Pintura de uma peca",
        "prompt": (
            "Peca impressa em 3D sendo pintada com pincel fino e tintas acrilicas, potes de "
            "tinta abertos na bancada, camadas de primer ja aplicadas, luz quente de luminaria "
            "de mesa."
        ),
    },
    {
        "key": "single_spool_closeup",
        "label": "Close de uma bobina",
        "prompt": (
            "Close de uma unica bobina de filamento PLA, fio enrolado com precisao mostrando "
            "o padrao em espiral, ponta do filamento presa no furo da borda, fundo neutro e "
            "iluminacao suave de estudio."
        ),
    },
]

SCENES_BY_KEY = {s["key"]: s for s in SCENES}


def build_prompt(scene: dict) -> str:
    """Monta o prompt final enviado ao modelo de imagem."""
    return f"{scene['prompt']} {_STYLE}"
