# Ajuda do Audio-SWARM

-   [Índice](#contents)

**Audio-SWARM**: formas de onda sonoras e criação em lote de capas de álbuns e ilustrações.

O Audio-SWARM cria ilustrações de formas de onda e outras visualizações de áudio, processa imagens em lote e pode associar capas a ficheiros de áudio e vídeo compatíveis.

-   **Criador de ondas sonoras** cria formas de onda convencionais com barras ou ondas sinusoidais lineares.
-   **Forma de onda circular** cria formas de onda circulares com barras, espectros radiais, composições circulares minimalistas e ondas sinusoidais circulares.
-   **Associador de capas em lote** associa imagens existentes a ficheiros de áudio e incorpora as capas quando o formato o permite.
-   **Cartaz de vídeo** associa imagens a ficheiros de vídeo e anexa imagens de cartaz aos contentores compatíveis.

A área de trabalho **Formato de saída** controla os formatos de imagem, a transparência, os fundos de cor sólida e as imagens de fundo. O Audio-SWARM exporta imagens raster e ilustrações vetoriais escaláveis. A opção **Gerar apenas a imagem, sem incorporação** ignora a incorporação de capas nos ficheiros de áudio e cria apenas ficheiros de imagem.

As ilustrações geradas podem ser utilizadas em capas de álbuns, obras de arte de formas de onda emolduradas, decoração de paredes e impressão de grande formato. As dimensões máximas dependem da área de trabalho e do modo: o Criador de ondas sonoras e os redimensionadores de imagens permitem dimensões até 12 000 píxeis; as ilustrações circulares suportam até 12 000 × 12 000 píxeis.

## Índice <!-- anchor: contents -->

-   [1. O que é o Audio-SWARM?](#what-is-swarm)
    ├── [Saída de imagem](#image-output)
    └── [Incorporação de ilustrações e preservação do áudio](#embedding-artwork-and-preserving-audio)
-   [2. Início rápido](#quick-start)
    ├── [Sobre os controlos deslizantes](#about-sliders)
    └── [Aviso sobre o Fluxo vertical](#warning-about-vertical-flow)
-   [3. Compreender a interface](#interface)
    └── [Área de trabalho Formato de saída](#output-format-workspace)
-   [4. Criador de ondas sonoras](#sound-wave-maker)
    ├── [Tela e resolução](#canvas-resolution)
    ├── [Estilo da forma de onda](#waveform-style)
    ├── [Sinusoidal](#sinusoidal)
    ├── [Cores](#colors)
    └── [Formato de saída](#output-format)
-   [5. Forma de onda circular](#circular-waveform)
    ├── [Definições partilhadas](#shared-settings)
    ├── [Modo: Forma de onda circular](#mode-circular-waveform)
    ├── [Modo: Espectro radial](#mode-radial-spectrum)
    ├── [Modo: Forma de onda circular minimalista](#mode-minimal-circular-waveform)
    ├── [Modo: Onda sinusoidal](#mode-sinusoidal-wave)
    └── [Cores e definições de saída partilhadas](#shared-colors-and-output-settings)
-   [6. Associador de capas em lote](#bulk-artwork-linker)
    ├── [Redimensionamento de imagens](#image-resizing)
    └── [Saída de áudio](#audio-output)
-   [7. Cartaz de vídeo](#video-poster)
    ├── [Redimensionamento de imagens](#image-resizing-1)
    └── [Saída de vídeo](#video-output)
-   [8. Processamento em lote e pastas de saída](#batch-output)
-   [9. Resolução e desempenho](#resolution-performance)
-   [10. Referência de cores e geometria](#colors-geometry)
-   [11. Interface de linha de comandos](#command-line)
-   [12. Resolução de problemas](#troubleshooting)
-   [13. Idiomas e contribuições](#languages-contributions)
-   [14. Ferramenta de tradução do Audio-SWARM](#translation-tool)
    ├── [Criar uma tradução](#creating-a-translation)
    ├── [Interface de tradução](#translation-interface)
    ├── [Importante!](#important)
    ├── [Projetos de tradução](#translation-projects)
    ├── [Os três botões na parte inferior](#the-three-buttons-at-the-bottom)
    └── [Sugestões para tradutores](#tips-for-translators)
-   [15. Enviar a tradução](#submit-translation)
-   [Traduzir o ficheiro de Ajuda](#translate-the-help-file)

## 1. O que é o Audio-SWARM? <!-- anchor: what-is-swarm -->

O **Audio-SWARM** cria ilustrações visuais a partir de ficheiros de áudio e pode adicionar imagens de capa a formatos de áudio e vídeo compatíveis. As suas principais áreas de trabalho são:

-   **Criador de ondas sonoras** cria barras de forma de onda convencionais ou uma onda sinusoidal. Disponibiliza fluxo de cor vertical ou horizontal, geometria das barras, cores, gradientes e definições de resolução.
-   **Forma de onda circular** cria barras de forma de onda circulares, visualizações de espectro radial, desenhos circulares minimalistas e ondas sinusoidais dispostas em anel.
-   **Formato de saída** controla o formato da imagem, a transparência, os fundos de cor sólida e as imagens de fundo das ilustrações.
-   **Associador de capas em lote** associa imagens existentes a ficheiros de áudio na pasta selecionada e incorpora as capas quando o formato de áudio o permite. Os ficheiros são associados pela ordem alfabética dos nomes.
-   **Cartaz de vídeo** associa imagens a ficheiros de vídeo e anexa a imagem como cartaz quando o contentor de vídeo o permite.
-   **Ajuda / Sobre / Tradução** contém a documentação, as informações da aplicação e a ferramenta de tradução.

### Saída de imagem <!-- anchor: image-output -->

O Criador de ondas sonoras e a Forma de onda circular suportam **PNG, JPG, WEBP, SVG e PDF**. SVG e PDF são formatos vetoriais e podem ser ampliados sem perda de qualidade. PNG suporta transparência. JPG não suporta transparência; ao selecionar JPG, a opção de transparência é automaticamente desativada. WEBP, SVG e PDF não são incorporados diretamente como capas de áudio. Quando é solicitada a incorporação de capas com um destes formatos, o Audio-SWARM utiliza uma cópia PNG para a capa incorporada e mantém o formato selecionado para a imagem independente.

### Incorporação de ilustrações e preservação do áudio <!-- anchor: embedding-artwork-and-preserving-audio -->

Quando o formato o permite, o Audio-SWARM incorpora ilustrações numa nova cópia de saída de ficheiros de áudio **MP3, OGG/OGA, FLAC, M4A e AIFF/AIF**. A incorporação de imagens em OGG/OGA e AIFF/AIF requer o pacote Python opcional `mutagen`. Neste fluxo de trabalho, WAV não permite incorporar imagens de capa; por isso, o ficheiro de áudio e a imagem são guardados lado a lado.

**AAC bruto é tratado separadamente:** o Audio-SWARM coloca o fluxo de áudio AAC original num contentor M4A e cria um ficheiro terminado em `_with_art.m4a`. O próprio fluxo de áudio não é recodificado nem reamostrado.

O Audio-SWARM não modifica o ficheiro de áudio de origem. Quando cria um ficheiro de saída com a ilustração incorporada, copia o fluxo de áudio codificado original sem o recodificar nem reamostrar. Pode ser utilizada uma cópia temporária para análise e cálculo da forma de onda; essa cópia é eliminada posteriormente e não é utilizada como áudio de saída guardado.

## 2. Início rápido <!-- anchor: quick-start -->

1.  **Escolha a entrada.** Em **Criador de ondas sonoras** ou **Forma de onda circular**, selecione um ficheiro de áudio compatível ou uma pasta para processamento em lote. Utilize Procurar ou arraste e largue um ficheiro ou uma pasta compatível na janela do Audio-SWARM.
    -   **Associador de capas em lote** necessita de uma pasta com ficheiros de áudio e imagens de capa.
    -   **Cartaz de vídeo** necessita de uma pasta com ficheiros de vídeo e as respetivas imagens de cartaz.
2.  **Selecione a área de trabalho** adequada à tarefa: Criador de ondas sonoras, Forma de onda circular, Formato de saída, Associador de capas em lote ou Cartaz de vídeo.
3.  Ajuste as definições. Se não souber por onde começar, utilize os valores predefinidos. O Criador de ondas sonoras e a Forma de onda circular utilizam PNG por predefinição. Utilize **Formato de saída** para escolher outro formato ou configurar um fundo.
4.  Prima o botão de geração ou processamento. Acompanhe o estado, a barra de progresso e o registo na parte inferior. Largar um ficheiro ou uma pasta apenas seleciona a entrada; não inicia o processamento.
5.  Quando o processamento terminar, verifique a pasta de saída indicada no registo ou na mensagem de conclusão.

O Criador de ondas sonoras e a Forma de onda circular processam pastas recursivamente e preservam a estrutura das subpastas de origem na saída. O Associador de capas em lote e o Cartaz de vídeo associam ficheiros na pasta selecionada utilizando listas de nomes ordenadas separadamente. Não tentam adivinhar que imagem pertence a cada ficheiro; confirme que a ordem alfabética produz os pares pretendidos.

### Sobre os controlos deslizantes <!-- anchor: about-sliders -->

![Os controlos deslizantes permitem ajustes muito precisos se clicar junto ao respetivo indicador](images/beside-cursor.png "align=center caption=alt")

Escolha o valor pretendido e, em seguida, ajuste-o gradualmente clicando junto ao indicador do controlo deslizante.

### Aviso sobre o Fluxo vertical <!-- anchor: warning-about-vertical-flow -->

![Aviso sobre Fluxo vertical](images/warning-vertical-flow.png "align=center caption=alt")

Em **Criador de ondas sonoras → Estilo da forma de onda → Fluxo vertical**, o processamento pode demorar muito mais do que com outras opções, sobretudo ao utilizar um gradiente multicolorido. O registo pode atualizar-se lentamente enquanto a imagem é renderizada. Imagens grandes e lotes extensos demoram mais; aguarde que a operação termine antes de fechar a aplicação.

## 3. Compreender a interface <!-- anchor: interface -->

O Audio-SWARM está organizado em áreas de trabalho no painel esquerdo:

-   **Criador de ondas sonoras:** barras de forma de onda linear ou onda sinusoidal linear.
-   **Forma de onda circular:** forma de onda circular, espectro radial, forma de onda circular minimalista ou onda sinusoidal circular.
-   **Formato de saída:** formato de imagem, transparência, cor de fundo sólida e opções de imagem de fundo.
-   **Associador de capas em lote:** associa ficheiros de imagem a ficheiros de áudio numa pasta.
-   **Cartaz de vídeo:** associa ficheiros de imagem a ficheiros de vídeo numa pasta.
-   **Ajuda / Sobre / Tradução:** documentação, informações da aplicação e ferramentas de tradução.

A caixa **Gerar apenas imagens** na barra lateral indica ao Criador de ondas sonoras e à Forma de onda circular que devem criar ficheiros de imagem sem incorporar ilustrações nos ficheiros de áudio.

### Área de trabalho Formato de saída <!-- anchor: output-format-workspace -->

-   **Formato da imagem de saída:** escolha PNG, JPG, WEBP, SVG ou PDF. SVG e PDF mantêm-se como formatos vetoriais escaláveis.
-   **Transparência:** disponível nos formatos que a suportam. JPG desativa automaticamente a transparência.
-   **Escolher a cor de fundo:** seleciona uma cor de fundo sólida. O controlo de cor fica bloqueado enquanto a transparência estiver ativa.
-   **Escolher imagem de fundo:** seleciona uma imagem para colocar por trás da forma de onda. A imagem de fundo pode ser utilizada com todos os formatos de saída. Para o processamento, a cópia de trabalho da imagem é redimensionada para que o lado mais comprido não exceda 6000 píxeis; isto não reduz as dimensões finais da ilustração.
-   **Preencher (cortar):** preenche a tela com a imagem de fundo, recortando-a conforme necessário.
-   **Mosaico (padrão):** repete a imagem de fundo por toda a tela. Defina o número de colunas, o espaçamento e a opacidade. **Ajustar as linhas exatamente (leve esticamento, sem margem)** adapta o padrão para preencher as linhas disponíveis sem margens; quando está desativado, as proporções da imagem são preservadas e podem ficar margens.
-   **Manter as imagens junto do áudio incorporado:** ativada por predefinição. Quando ativa, a imagem independente em resolução total é mantida após a incorporação bem-sucedida da capa no áudio. Quando desativada, é eliminada após a incorporação bem-sucedida. Se a incorporação falhar, a imagem independente é mantida.

Outros elementos da interface:

-   **Campo do caminho de entrada e Procurar:** selecionam um ficheiro ou uma pasta para a área de trabalho ativa.
-   **Arrastar e largar:** largue um ficheiro de áudio ou uma pasta compatível na aplicação para selecionar a entrada. Em **Formato de saída**, largar uma imagem seleciona-a como imagem de fundo; não é possível largar outros tipos de item.
-   **Seletor de idioma:** altera o idioma da interface e carrega o documento de Ajuda correspondente, quando disponível. Se não existir um documento de Ajuda traduzido, o Audio-SWARM utiliza o ficheiro em inglês.
-   **Barra de progresso e linha de estado:** mostram a operação atual e o respetivo progresso.
-   **Registo:** guarda informações sobre ficheiros encontrados, saídas criadas, avisos e erros.
-   **Cancelar:** solicita a interrupção de um lote ativo. Um ficheiro que já esteja a ser renderizado ou codificado poderá ter de concluir a etapa atual antes de o cancelamento produzir efeito.

Algumas definições são partilhadas. Em particular, as cores, a direção do gradiente, o formato de saída, a transparência e as definições de fundo aplicam-se ao Criador de ondas sonoras e à Forma de onda circular. A geometria da forma de onda selecionada no Criador de ondas sonoras também afeta os modos circulares com barras. Altere as definições partilhadas, regresse à área de trabalho pretendida e inicie aí a geração.

Algumas páginas são mais altas do que a janela. Utilize a barra de deslocamento vertical ou a roda do rato para aceder aos controlos mais abaixo.

## 4. Criador de ondas sonoras <!-- anchor: sound-wave-maker -->

![Exemplo de uma forma de onda com gradiente vertical](images/sound-wave-maker.png "align=center caption=alt")

O Criador de ondas sonoras cria uma imagem a partir de cada ficheiro de áudio compatível. Os seus separadores agrupam os controlos por finalidade.

No processamento de pastas, os resultados são colocados em `Waveform_Outputs`, com as subpastas de origem reproduzidas na estrutura de saída. Com **Gerar apenas imagens** ativado, as imagens são colocadas em `Images_only`. Para um único ficheiro de entrada, a saída é colocada junto do ficheiro de origem.

### Tela e resolução <!-- anchor: canvas-resolution -->

-   **Predefinições da tela:** escolha um tamanho e uma proporção de tela predefinidos. A seleção de uma predefinição define a largura e a altura.
-   **Limite da largura da tela / Limite da altura da tela:** definem as dimensões da imagem entre 10 e 12 000 píxeis.
-   **Quantidade de hastes:** controla o número de barras, entre 20 e 650. Menos barras produzem uma forma de onda mais simples e menos densa; mais barras criam uma forma de onda mais densa e podem aumentar o tempo de processamento.
-   **Resolução das fatias do gradiente:** controla o número de fatias de cor utilizadas para renderizar gradientes, entre 5 e 200. Mais fatias podem produzir transições mais suaves, mas também aumentar o tempo de processamento, sobretudo com Fluxo vertical.
-   **DPI (resolução de impressão):** define os metadados de resolução de impressão da imagem. Não altera as dimensões em píxeis. Com as mesmas dimensões em píxeis, um DPI mais elevado corresponde a uma impressão física menor.

### Estilo da forma de onda <!-- anchor: waveform-style -->

**Direção do gradiente**

-   **Fluxo vertical (medidor de picos — as cores mudam com a altura)** aplica as cores do gradiente ao longo da altura de cada barra.
-   **Fluxo horizontal (onda temporal — as cores mudam da esquerda para a direita)** aplica as cores ao longo da forma de onda, da esquerda para a direita.

**Geometria da forma de onda**

-   **Barras clássicas padrão (topos retangulares planos):** barras retangulares com extremidades planas.
-   **Cápsulas suaves (extremidades arredondadas):** barras com extremidades arredondadas.
-   **Indicadores em forma de pirulito (picos circulares):** hastes estreitas com uma extremidade circular em cada pico.
-   **Picos aguçados (seta pontiaguda / picos em forma de lápis):** barras que afunilam até picos pontiagudos.
-   **Seta-lança (haste estreita com ponta):** barras com extremidades em forma de seta.

Cada barra representa a amplitude do sinal de áudio durante um intervalo curto. A altura reflete o nível do sinal; a definição de geometria altera a forma como o pico da barra é desenhado.

### Sinusoidal <!-- anchor: sinusoidal -->

A seleção do separador **Sinusoidal** substitui as barras convencionais por uma onda oscilante contínua. As mesmas definições estão disponíveis nos modos sinusoidais linear e circular, sendo acrescentados controlos de raio para o modo circular.

-   **Ciclos de oscilação:** define o número de ciclos completos da onda ao longo da linha. O intervalo disponível é de 1 a 1000.
-   **Amplitude:** controla a dimensão das oscilações dentro da área de desenho disponível.
-   **Compressão:** altera a distribuição dos ciclos ao longo da linha. Valores positivos concentram os ciclos no centro; valores negativos concentram-nos nas extremidades; zero mantém uma distribuição uniforme.
-   **Forma de onda:** seleciona **Seno**, **Triângulo**, **Dente de serra** ou **Quadrada**.
-   **Arredondamento dos picos:** altera o carácter dos picos. Numa onda sinusoidal, valores mais baixos tornam a forma mais pontiaguda e valores mais altos tornam-na mais arredondada. Nas outras formas de onda, ajusta o carácter harmónico.
-   **Envelope:** controla a variação da amplitude da onda ao longo do seu comprimento:
    -   **Seguir áudio:** acompanha o perfil de amplitude do áudio.
    -   **Suave:** suaviza as alterações de amplitude determinadas pelo áudio.
    -   **Marcado:** aumenta o contraste entre as partes mais baixas e mais altas do áudio.
    -   **Sino:** aplica um perfil determinado pelo áudio, com maior peso no centro.
    -   **Extremidades:** aplica um perfil determinado pelo áudio, com maior peso nas extremidades.
    -   **Entrada gradual:** aplica um perfil determinado pelo áudio que aumenta a partir do início.
    -   **Saída gradual:** aplica um perfil determinado pelo áudio que diminui em direção ao fim.
    -   **Plano:** produz uma amplitude constante e não utiliza o sinal de áudio. Cria uma onda uniforme e é útil para testar as outras definições sinusoidais.
-   **Espessura da linha:** controla a espessura da linha renderizada.

O modo sinusoidal linear utiliza as dimensões da tela, as cores, as definições de gradiente e as opções de Formato de saída do Criador de ondas sonoras. Quando o separador Sinusoidal está ativo, a onda sinusoidal é renderizada em vez das barras convencionais.

### Cores <!-- anchor: colors -->

O separador Cores permite criar um gradiente ou utilizar uma única cor sólida.

-   **Nós de cor:** cada botão de cor do nó representa uma paragem de cor. Clique nele para abrir o seletor de cores. A barra de pré-visualização mostra a mistura das cores selecionadas.
-   **Adicionar nó de cor:** adiciona outra paragem ao gradiente. São suportados até 24 nós.
-   **Remover o último nó:** remove uma paragem de cor. O modo de gradiente mantém pelo menos dois nós.
-   **Inverter a direção de processamento das coordenadas centrais da camada (fluxo vetorial inverso):** inverte a ordem das cores do gradiente.
-   **⚡ Ativar o modo de cor sólida uniforme (ultrarrápido / sem fatias):** utiliza uma única cor selecionada em toda a forma de onda, sem processamento de fatias de gradiente. É mais rápido, sobretudo com Fluxo vertical. A inversão do fluxo de cor e o processamento das fatias do gradiente ficam desativados neste modo.

### Formato de saída <!-- anchor: output-format -->

Utilize a área de trabalho separada **Formato de saída** para escolher PNG, JPG, WEBP, SVG ou PDF, configurar a transparência e selecionar um fundo de cor sólida ou uma imagem de fundo. Consulte a descrição de Formato de saída na secção da interface e as definições partilhadas descritas em Forma de onda circular.

## 5. Forma de onda circular <!-- anchor: circular-waveform -->

![Forma de onda circular para fora --- estilo geométrico Cápsulas suaves](images/circular-waveform.png "align=center caption=alt")

A Forma de onda circular cria visualizações circulares a partir de ficheiros de áudio. Selecione um dos modos disponíveis.

### Definições partilhadas <!-- anchor: shared-settings -->

-   **Tamanho de saída (pixels quadrados):** define as dimensões quadradas da imagem, entre 256 e 12 000 píxeis por lado.
-   **Rotação (graus):** roda a ilustração gerada entre 0° e 359°.

### Modo: Forma de onda circular <!-- anchor: mode-circular-waveform -->

Apresenta barras de forma de onda dispostas em círculo.

-   **Raio interno:** controla o tamanho do espaço vazio no centro.
-   **Para fora / Para dentro:** determina se as barras se estendem para fora da linha de base circular, em direção ao centro ou em ambas as direções. Pelo menos uma direção permanece sempre selecionada.
-   **Geometria da forma de onda:** utiliza a geometria selecionada em Criador de ondas sonoras → Estilo da forma de onda.

### Modo: Espectro radial <!-- anchor: mode-radial-spectrum -->

Apresenta a energia das frequências de áudio como barras radiais dispostas em círculo.

-   **Raio interno:** controla o tamanho da abertura central.
-   **Bandas de frequência:** define o número de bandas de frequência representadas em redor do círculo.
-   **Sensibilidade:** controla a intensidade visual das barras do espectro.
-   **Para fora / Para dentro:** determina a direção em que as barras se estendem.

### Modo: Forma de onda circular minimalista <!-- anchor: mode-minimal-circular-waveform -->

Desenha uma linha contínua em círculo em vez de barras individuais.

-   **Raio base:** controla o raio base da linha circular.
-   **Amplitude da onda:** controla o quanto a linha se afasta do raio base.
-   **Espessura da linha:** controla a espessura da linha.

Este modo não utiliza o seletor de geometria da forma de onda nem os controlos de direção Para dentro/Para fora.

### Modo: Onda sinusoidal <!-- anchor: mode-sinusoidal-wave -->

Desenha uma onda sinusoidal contínua em redor de um anel. Utiliza os mesmos controlos **Ciclos de oscilação**, **Amplitude**, **Compressão**, **Forma de onda**, **Arredondamento dos picos**, **Envelope** e **Espessura da linha** descritos na secção Criador de ondas sonoras → Sinusoidal.

-   **Raio interno:** define o limite interior do anel.
-   **Raio externo:** define o limite exterior do anel.

A onda sinusoidal utiliza o tamanho da tela circular, a rotação, as cores, as definições de gradiente e as opções de Formato de saída.

### Cores e definições de saída partilhadas <!-- anchor: shared-colors-and-output-settings -->

A Forma de onda circular partilha com o Criador de ondas sonoras os nós de cor, a direção do gradiente, o formato de saída, a transparência, as definições de fundo, o DPI e a preferência de incorporação de ilustrações. As definições Fluxo vertical e Fluxo horizontal em Criador de ondas sonoras → Estilo da forma de onda também afetam a aplicação das cores do gradiente às ilustrações circulares.

No processamento de pastas, os resultados são colocados em `Circular_Waveform_Outputs`, com as subpastas de origem reproduzidas na estrutura de saída. Com **Gerar apenas imagens** ativado, as imagens são colocadas em `Images_only`. Os diferentes modos circulares utilizam sufixos distintos nos nomes dos ficheiros.

## 6. Associador de capas em lote <!-- anchor: bulk-artwork-linker -->

O Associador de capas em lote associa ficheiros de áudio compatíveis (**MP3, OGG/OGA, OPUS, WAV, FLAC, M4A, AAC, AIFF/AIF**) a imagens **PNG, JPG ou JPEG** na pasta selecionada.

Ordena separadamente as listas de nomes dos ficheiros de áudio e das imagens e, em seguida, associa os ficheiros pela posição nessas listas. Antes de começar, renomeie os ficheiros para que a ordem alfabética corresponda aos pares pretendidos. A ferramenta analisa apenas o nível superior da pasta selecionada, não as subpastas. Se o número de ficheiros de áudio e de imagens for diferente, processa apenas os pares completos disponíveis e regista um aviso.

### Redimensionamento de imagens <!-- anchor: image-resizing -->

O redimensionador opcional pode utilizar uma predefinição ou uma largura e altura personalizadas entre 10 e 12 000 píxeis. Com a preservação da proporção ativada, a imagem é ajustada à tela de destino e pode ser acrescentado preenchimento. Com a preservação da proporção desativada, a imagem é esticada para as dimensões exatas. O redimensionamento requer Pillow; se Pillow não estiver disponível, é utilizada a imagem original.

### Saída de áudio <!-- anchor: audio-output -->

Quando a incorporação é suportada, os resultados MP3, OGG/OGA, FLAC, M4A e AIFF/AIF são gravados como novos ficheiros com `_with_art` no nome. As entradas AAC brutas são colocadas num contentor M4A com o fluxo de áudio AAC inalterado. Neste fluxo de trabalho, WAV não guarda capas incorporadas; por isso, o áudio e a imagem são guardados lado a lado. A incorporação de ilustrações em OGG/OGA e AIFF/AIF requer Mutagen.

**O Audio-SWARM nunca recodifica, reprocessa, transforma ou modifica de qualquer outra forma o fluxo de áudio original.** A saída de áudio é uma cópia direta dos dados de áudio originais, à qual a ilustração é adicionada separadamente quando a incorporação é suportada. Não há perda de qualidade de áudio por recodificação, porque não ocorre qualquer recodificação.

Os resultados são colocados em `Merged_Tracks_Outputs`.

## 7. Cartaz de vídeo <!-- anchor: video-poster -->

O Cartaz de vídeo associa ficheiros de vídeo a imagens correspondentes e anexa a imagem ao vídeo como ilustração de cartaz.

Os contentores de vídeo suportados são **MP4, M4V, MOV e MKV**. As imagens correspondentes suportadas são PNG, JPG e JPEG. A ferramenta ordena separadamente as listas de nomes dos vídeos e das imagens e associa os ficheiros pela posição. Se necessário, renomeie os ficheiros para que a ordem alfabética corresponda aos pares pretendidos. A ferramenta analisa apenas o nível superior da pasta selecionada e não procura nas subpastas. Se as duas listas tiverem números diferentes de ficheiros, são processados apenas os pares completos disponíveis e é registado um aviso.

### Redimensionamento de imagens <!-- anchor: image-resizing-1 -->

O redimensionador opcional utiliza os mesmos controlos de predefinições e dimensões personalizadas do Associador de capas em lote. A largura e a altura podem ser definidas entre 10 e 12 000 píxeis. Com a preservação da proporção ativada, a imagem é ajustada à tela de destino; caso contrário, é esticada para as dimensões exatas.

### Saída de vídeo <!-- anchor: video-output -->

Os resultados são colocados em `Video_Poster_Outputs`. Os fluxos de vídeo e áudio são copiados sem recodificação; a imagem de cartaz é anexada ao contentor de saída.

## 8. Processamento em lote e pastas de saída <!-- anchor: batch-output -->

O Criador de ondas sonoras e a Forma de onda circular processam pastas recursivamente. As respetivas pastas de saída preservam a árvore de subpastas de origem, pelo que ficheiros com o mesmo nome em pastas de origem diferentes não entram em conflito. O Associador de capas em lote e o Cartaz de vídeo processam apenas o nível superior da pasta selecionada.

-   Criador de ondas sonoras: `Waveform_Outputs`
-   Forma de onda circular: `Circular_Waveform_Outputs`
-   Associador de capas em lote: `Merged_Tracks_Outputs`
-   Cartaz de vídeo: `Video_Poster_Outputs`
-   Gerar apenas imagens: `Images_only`

Para um único ficheiro de áudio no Criador de ondas sonoras ou na Forma de onda circular, a saída é colocada junto do ficheiro de origem. Antes de iniciar um lote grande, confirme a pasta selecionada e o local de saída. A execução repetida da mesma tarefa pode substituir uma saída existente com o mesmo nome. Mantenha cópias de segurança dos ficheiros importantes e evite colocar ficheiros de entrada não relacionados dentro das pastas de saída geradas.

## 9. Resolução e desempenho <!-- anchor: resolution-performance -->

A largura e a altura da tela definem as dimensões da imagem em píxeis. O Criador de ondas sonoras e os redimensionadores de imagens permitem dimensões entre 10 e 12 000 píxeis. As ilustrações circulares utilizam uma tela quadrada entre 256 e 12 000 píxeis por lado. O DPI controla os metadados de resolução de impressão e não altera as dimensões em píxeis.

Imagens maiores necessitam de mais memória e tempo de processamento e produzem ficheiros maiores. Uma quantidade maior de barras produz mais barras e pode tornar cada barra mais estreita. A resolução das fatias do gradiente controla o número de etapas de cor discretas utilizadas nos estilos de gradiente por fatias; mais fatias podem criar transições mais suaves, mas podem demorar mais tempo.

A cor sólida uniforme evita o processamento das fatias do gradiente. Para um primeiro teste, utilize um tamanho de imagem moderado e um pequeno número de ficheiros de entrada antes de renderizar um lote muito grande.

## 10. Referência de cores e geometria <!-- anchor: colors-geometry -->

-   **Barras clássicas padrão / Retângulo:** barras convencionais com extremidades planas.
-   **Cápsulas suaves:** barras com extremidades arredondadas.
-   **Pirulito:** uma haste estreita com uma extremidade circular no pico.
-   **Picos aguçados:** barras que afunilam até picos triangulares pontiagudos.
-   **Seta-lança:** hastes com uma extremidade distinta em forma de seta.

Utilize **Fluxo vertical** quando pretender que a cor mude ao longo da altura de cada barra. Utilize **Fluxo horizontal** quando o gradiente deve atravessar a forma de onda de um lado ao outro. **Cor sólida** utiliza uma única cor e evita o processamento das fatias do gradiente. Os nós de cor definem as paragens do gradiente; a pré-visualização mostra a respetiva ordem.

## 11. Interface de linha de comandos <!-- anchor: command-line -->

O Audio-SWARM inclui uma interface de linha de comandos que utiliza o mesmo núcleo de processamento da aplicação de ambiente de trabalho. Não abre a interface gráfica.

Execute os comandos a partir da pasta do projeto Audio-SWARM:

`python3 -m app.cli --help`

Comandos disponíveis:

-   `waveform` renderiza imagens de formas de onda convencionais a partir de um ficheiro de áudio ou de uma pasta.
-   `circular` renderiza formas de onda circulares, espectros radiais ou visualizações circulares minimalistas.
-   `sinusoidal` renderiza uma onda sinusoidal linear ou circular.
-   `artwork` incorpora ilustrações em faixas de áudio numa pasta.
-   `languages` apresenta os códigos de idioma disponíveis na CLI.

Exemplos:
```
python3 -m app.cli waveform song.mp3
python3 -m app.cli waveform song.mp3 --colors "#00FF00,#FFFF00,#FF0000"
python3 -m app.cli circular song.mp3 --mode spectrum
python3 -m app.cli sinusoidal song.mp3 --wave-mode circular --cycles 60
python3 -m app.cli artwork ./Album
python3 -m app.cli languages
```

Utilize `--lang` para selecionar o idioma das mensagens da CLI e `--quiet` para ocultar mensagens de progresso rotineiras. Para consultar todas as opções de um comando, acrescente `--help`, por exemplo:

`python3 -m app.cli sinusoidal --help`

## 12. Resolução de problemas <!-- anchor: troubleshooting -->

-   **Não foram encontrados ficheiros:** confirme se o caminho está correto e contém um tipo de ficheiro suportado pela área de trabalho selecionada.
-   **Capas em falta ou associação incompleta:** o Associador de capas em lote e o Cartaz de vídeo associam listas ordenadas separadamente pela posição. Verifique os nomes e a quantidade de ficheiros em cada lista.
-   **Local de saída inesperado:** consulte a mensagem de conclusão e o nome da pasta de saída da área de trabalho.
-   **Um ficheiro foi substituído:** os nomes de saída podem coincidir com os de execuções anteriores. Faça cópias de segurança dos resultados ou mova-os antes de repetir um lote.
-   **Falha na incorporação:** consulte o registo da aplicação e confirme que FFmpeg está instalado e consegue ler o ficheiro de origem. Alguns formatos de áudio também requerem Mutagen.
-   **Renderização lenta ou utilização elevada de memória:** reduza as dimensões em píxeis, o tamanho do lote ou a quantidade de barras e fatias do gradiente.
-   **A Ajuda de um idioma está em falta:** o Audio-SWARM utiliza `help/en.md` se o ficheiro de Ajuda do idioma selecionado não estiver disponível.

Se o problema persistir, guarde o texto do registo e indique a área de trabalho, o modo, o formato do ficheiro e as definições selecionadas ao comunicar o problema.

## 13. Idiomas e contribuições <!-- anchor: languages-contributions -->

As traduções da interface são guardadas como ficheiros JSON em `languages/`. Os documentos de Ajuda são ficheiros Markdown em `help/` e os documentos Sobre são ficheiros Markdown em `about/`. Tanto os ficheiros JSON como os Markdown utilizam o código do idioma como nome de ficheiro, por exemplo, `en.md` = inglês, `fr.md` = francês ou `ja.md` = japonês.

Para contribuir com uma tradução, pode fazê-lo diretamente na interface do Audio-SWARM, em Ajuda / Sobre / Tradução → separador Tradução.

## 14. Ferramenta de tradução do Audio-SWARM <!-- anchor: translation-tool -->

[Enviar a sua tradução no GitHub](https://github.com/PatLabGit/Audio-SWARM/discussions/1)

A ferramenta de tradução permite traduzir o Audio-SWARM para outro idioma ou corrigir uma tradução existente diretamente na aplicação. Também permite verificar imediatamente se o texto traduzido de uma função é demasiado comprido. Não é necessário editar ficheiros JSON manualmente.

![A ferramenta de tradução dentro do Audio-SWARM](images/english-to-french.jpg "align=center caption=alt")

### Criar uma tradução <!-- anchor: creating-a-translation -->

Clique em **New Translation** para criar um projeto de tradução.

Será apresentada uma janela com dois seletores de idioma:

![Criar uma nova tradução](images/new-translation.jpg "align=center caption=alt")

-   **Translate from:** o idioma original a partir do qual pretende traduzir. Recomenda-se o inglês, mas pode selecionar outro idioma. Esta lista contém apenas idiomas para os quais já existe uma tradução no Audio-SWARM.
-   **Translate to:** o idioma para o qual pretende traduzir. A lista contém 172 idiomas disponíveis no dicionário de idiomas. O Audio-SWARM utiliza os códigos de duas letras ISO 639-1. Há uma exceção: `tw` não é um código oficial ISO 639-1. É utilizado como código personalizado para chinês tradicional, em vez de `zh-TW` ou `zh-Hant`. Por simplicidade, foi mantido o sistema de códigos de duas letras e adiados códigos de três letras como `pcm`.

Depois de selecionar os dois idiomas, clique em **OK** para criar a tradução.

O Audio-SWARM cria um novo ficheiro de idioma com base numa cópia do idioma de origem. Assim, a nova tradução contém inicialmente o texto original, incluindo caracteres especiais, emojis, quebras de linha e variáveis como `{filename}` ou `{value}`. Nada é removido ou substituído automaticamente.

O novo idioma é então adicionado aos seus projetos de tradução.

### Interface de tradução <!-- anchor: translation-interface -->

O editor apresenta duas colunas:

-   **Coluna esquerda — Origem:** apresenta o texto original do idioma selecionado no campo **Translate from**. Esta coluna é apenas de referência e não pode ser modificada. Pode selecionar palavras ou frases e utilizar %% Ctrl %% + %% C %% para copiar texto caso apague acidentalmente algo na outra coluna. Essa é a única ação disponível nesta coluna.
-   **Coluna direita — Tradução:** apresenta o texto do ficheiro do idioma de destino. É aqui que escreve ou corrige as traduções.

Cada entrada corresponde à mesma entrada no idioma de origem. As secções estão separadas para facilitar a navegação.

Clique numa entrada de tradução para a editar. Quando necessário, pode selecionar, copiar e colar texto entre as duas colunas.

### Importante! <!-- anchor: important -->

-   **Mantenha intactos os elementos especiais, como `{variáveis}`, `\\n`, a pontuação e outros marcadores de formatação**, sempre que sejam necessários no texto original. Estes elementos podem ser utilizados pelo Audio-SWARM e não devem ser removidos acidentalmente.

#### Pode deixar entradas por traduzir e voltar a elas mais tarde, clicando no botão Guardar.

### Projetos de tradução <!-- anchor: translation-projects -->

A lista de projetos contém os idiomas que criou ou nos quais está atualmente a trabalhar.

![Projetos de tradução](images/translation-project.jpg "align=center caption=alt")

Se estiver a trabalhar em várias traduções, selecione na lista de projetos o idioma que pretende editar. Pode alternar entre projetos sem criar uma nova tradução de cada vez.

As traduções são guardadas nos respetivos ficheiros de idioma, pelo que cada projeto permanece separado.

### Os três botões na parte inferior <!-- anchor: the-three-buttons-at-the-bottom -->

**New Translation**

Cria um novo projeto de tradução. Escolha o idioma de origem em **Translate from:** e o idioma de destino em **Translate to:**. O ficheiro do idioma de destino é criado a partir do ficheiro do idioma de origem e registado como projeto de tradução.

**Save Translation**

Guarda a tradução atual no respetivo ficheiro de idioma. Pode guardar o trabalho em qualquer altura, mesmo que a tradução esteja incompleta.

Recomenda-se que guarde regularmente durante a tradução.

**Reload GUI**

Recarrega a interface do Audio-SWARM utilizando o idioma do projeto de tradução **atualmente selecionado**.

Este botão é particularmente útil durante a tradução, pois permite ver o trabalho na aplicação real, em vez de depender apenas do texto apresentado no editor.

Por exemplo:

1. Traduza várias entradas.
2. Clique em **Save Translation**.
3. Clique em **Reload GUI**.
4. O Audio-SWARM muda a interface para o idioma que está a traduzir.
5. Verifique menus, botões, separadores, etiquetas e outros elementos da interface no respetivo contexto real.

Esta é uma pré-visualização em tempo real da tradução dentro do Audio-SWARM. Ajuda a identificar texto demasiado comprido, pouco claro, incorreto ou inadequado à interface.

**Importante:** Reload GUI altera o idioma apresentado atualmente pelo Audio-SWARM. Se a tradução estiver incompleta, as entradas ainda não traduzidas podem continuar a aparecer no idioma original. Isto é normal e permite continuar a utilizar a aplicação durante a tradução. **Não elimine entradas antes de clicar em Save!** Caso contrário, algumas partes da interface ficarão sem texto quando clicar em Reload GUI no idioma que está a traduzir.

Pode regressar a outro idioma através do mecanismo de seleção/recarregamento de idioma junto de Tema.

### Sugestões para tradutores <!-- anchor: tips-for-translators -->

-   Não é necessário traduzir tudo numa única sessão.
-   Guarde o trabalho regularmente.
-   Utilize Reload GUI para verificar as traduções no respetivo contexto.
-   Prefira uma linguagem clara, natural e concisa, adequada a interfaces de software.
-   Evite traduções desnecessariamente longas para botões, separadores e etiquetas.
-   Não modifique variáveis, marcadores de formatação ou caracteres especiais, exceto se souber que devem ser alterados.
-   Se uma tradução parecer estranha na aplicação, regresse ao editor, corrija-a, guarde e volte a carregar a interface.

## [Enviar a tradução](https://github.com/PatLabGit/Audio-SWARM/discussions/1) <!-- anchor: submit-translation -->

Se pretender contribuir com uma tradução para o Audio-SWARM, pode enviar o ficheiro do idioma traduzido.

1. **Localize o ficheiro de tradução.** Abra a pasta de instalação do Audio-SWARM e encontre a pasta **`languages`** (visível junto de `main.py` e do iniciador do Audio-SWARM). Abra-a e localize o ficheiro com o **código de duas letras do idioma que traduziu** (por exemplo, `fr` para francês, `de` para alemão ou `ja` para japonês). Dependendo das definições do sistema operativo, a extensão `.json` poderá não estar visível.
2. Visite a página [**Audio-SWARM GitHub Discussions**](https://github.com/PatLabGit/Audio-SWARM/discussions/1).
3. Abra a discussão de envio de traduções e anexe o ficheiro ao seu comentário.

Não é necessário modificar o código-fonte nem enviar um pull request.

Pode utilizar uma conta GitHub com pseudónimo, se preferir não divulgar a sua identidade real.

Todas as contribuições são bem-vindas. Obrigado por ajudar a disponibilizar o Audio-SWARM a mais pessoas!

## Traduzir o ficheiro de Ajuda <!-- anchor: translate-the-help-file -->

**Copie o ficheiro inglês da pasta `help`**, traduza o texto e os títulos e guarde-o utilizando o código de idioma correto. Mantenha inalterados os comentários de âncora HTML da Ajuda e os destinos do índice para que as ligações das secções continuem a funcionar. Guarde o ficheiro em UTF-8!

Não traduza nomes de ficheiros, exemplos de código, identificadores de definições ou nomes de pastas quando estes tiverem de corresponder à aplicação real. Mantenha as traduções alinhadas com o ficheiro mestre em inglês e assinale formulações pouco claras ou comportamentos desatualizados. Se faltar um ficheiro de Ajuda ou Sobre específico de um idioma, o Audio-SWARM utiliza o documento correspondente em inglês.
