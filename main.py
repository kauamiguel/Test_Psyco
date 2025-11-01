
'''
NOME DO TESTE: Corsi Block-Tapping Task (Versão Modificada)
O QUE MEDE: Memória de trabalho visuoespacial
Foco: lembrar posições e sequências no espaço.
'''

from psychopy import visual, core, event, data
import random
import os

# --- Configurações do Experimento ---
N_BLOCOS = 9
COR_BLOCO = 'green'  # Alterado para verde
COR_DESTAQUE = 'yellow'
DURACAO_DESTAQUE = 0.5  # em segundos
DURACAO_INTERVALO = 0.2 # em segundos
SPAN_INICIAL = 2
TENTATIVAS_POR_SPAN = 2

# --- Janela e Mouse ---
# Janela configurada para um tamanho grande, sem tela cheia.
win = visual.Window(size=(1024, 768), color='black', units='height')
mouse = event.Mouse(win=win)
mouse.setVisible(1)

# --- Posições dos Blocos (distribuição pseudo-aleatória) ---
posicoes = [
    (-0.3, 0.3), (0, 0.35), (0.3, 0.3),
    (-0.35, 0), (0.05, 0), (0.35, 0),
    (-0.3, -0.3), (0, -0.35), (0.3, -0.3)
]

# --- Criar os estímulos dos blocos e números ---
blocos = []
numeros_blocos = []
for i in range(N_BLOCOS):
    # Criar o bloco
    bloco = visual.Rect(
        win=win,
        width=0.15,
        height=0.15,
        pos=posicoes[i],
        fillColor=COR_BLOCO,
        lineColor='white'
    )
    blocos.append(bloco)
    
    # Criar o número para o bloco
    numero = visual.TextStim(
        win=win,
        text=str(i + 1),
        pos=posicoes[i],
        color='white',
        height=0.07
    )
    numeros_blocos.append(numero)

# --- Estímulos de UI (Botão, Textos) ---
# Botão de Iniciar centralizado
botao_iniciar = visual.Rect(win, width=0.4, height=0.15, pos=(0, 0), fillColor='darkgrey')
texto_botao = visual.TextStim(win, text='Iniciar', pos=(0, 0), color='white')

texto_final = visual.TextStim(win, text="O teste terminou. Obrigado por participar!")

# --- Coletor de Dados ---
exp_info = {'participante': '001'}
exp_name = 'Corsi Block Tapping'
if not os.path.exists('data'):
    os.makedirs('data')
file_name = os.path.join('data', f"{exp_name}_{exp_info['participante']}_{data.getDateStr()}")

thisExp = data.ExperimentHandler(name=exp_name, version='',
    extraInfo=exp_info, runtimeInfo=None,
    originPath=None,
    savePickle=True, saveWideText=True,
    dataFileName=file_name)

# =================================================
# --- INÍCIO DO EXPERIMENTO ---
# =================================================

# 1. Tela de Iniciar somente com o botão
while not mouse.isPressedIn(botao_iniciar):
    botao_iniciar.draw()
    texto_botao.draw()
    win.flip()

mouse.getPressed() # Limpa cliques pendentes

# 2. Loop Principal do Teste (Lógica de Escada)
span_atual = SPAN_INICIAL
erros_no_span = 0
pontuacao_final = 0

while True:
    erros_no_span = 0
    
    for tentativa in range(TENTATIVAS_POR_SPAN):
        sequencia_correta = random.sample(range(N_BLOCOS), span_atual)
        resposta_usuario = []
        
        core.wait(1.0)

        # --- Fase de Apresentação ---
        for indice_bloco in sequencia_correta:
            for i in range(N_BLOCOS):
                blocos[i].draw()
                numeros_blocos[i].draw()
            win.flip()
            core.wait(DURACAO_INTERVALO)

            blocos[indice_bloco].fillColor = COR_DESTAQUE
            for i in range(N_BLOCOS):
                blocos[i].draw()
                numeros_blocos[i].draw()
            win.flip()
            core.wait(DURACAO_DESTAQUE)

            blocos[indice_bloco].fillColor = COR_BLOCO
            for i in range(N_BLOCOS):
                blocos[i].draw()
                numeros_blocos[i].draw()
            win.flip()
            core.wait(DURACAO_INTERVALO)

        # --- Fase de Resposta ---
        event.clearEvents(eventType='mouse')
        while len(resposta_usuario) < span_atual:
            for i in range(N_BLOCOS):
                blocos[i].draw()
                numeros_blocos[i].draw()
            win.flip()

            if mouse.getPressed()[0]:
                for i, bloco in enumerate(blocos):
                    if mouse.isPressedIn(bloco, buttons=[0]):
                        bloco.fillColor = COR_DESTAQUE
                        for j in range(N_BLOCOS):
                            blocos[j].draw()
                            numeros_blocos[j].draw()
                        win.flip()
                        core.wait(0.1)
                        bloco.fillColor = COR_BLOCO
                        
                        resposta_usuario.append(i)
                        # Evita múltiplos registros de um só clique longo
                        while mouse.getPressed()[0]: pass 
                        break
        
        # --- Verificação e Salvamento ---
        correto = 1 if resposta_usuario == sequencia_correta else 0
        if correto:
            pontuacao_final += 1
        
        thisExp.addData('span', span_atual)
        thisExp.addData('tentativa', tentativa + 1)
        thisExp.addData('sequencia_correta', str(sequencia_correta))
        thisExp.addData('resposta_usuario', str(resposta_usuario))
        thisExp.addData('correto', correto)
        thisExp.nextEntry()

        if not correto:
            erros_no_span += 1

    if erros_no_span == TENTATIVAS_POR_SPAN:
        break
    else:
        span_atual += 1

# 3. Finalização e Pontuação
texto_pontuacao = f"O teste terminou.\n\nSua pontuação: {pontuacao_final} sequências corretas."
texto_final.setText(texto_pontuacao)
texto_final.draw()
win.flip()
core.wait(5.0) # Espera 5 segundos para mostrar a pontuação

# --- Salva os dados e fecha ---
thisExp.saveAsWideText(file_name + '.csv', delim=',')
thisExp.abort()
win.close()
core.quit()
