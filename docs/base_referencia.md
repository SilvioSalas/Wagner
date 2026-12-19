# Manual de Referência — Operação de uma Microrrede Fotovoltaica com BESS
**Versão:** 1.0  
**Natureza:** documento técnico fictício, elaborado exclusivamente para demonstração e validação de grounding.

## 1. Objetivo e limites de aplicação

Este manual estabelece regras simplificadas para a operação de uma microrrede composta por geração fotovoltaica (FV), sistema de armazenamento de energia em baterias (BESS), cargas locais e conexão com a rede da concessionária. Seu conteúdo é a única fonte autorizada para o assistente demonstrativo associado a este projeto.

A microrrede considerada neste documento possui um barramento CA comum. O inversor fotovoltaico injeta potência ativa quando há recurso solar disponível. O conversor bidirecional do BESS pode operar em carga ou descarga. Um controlador supervisório recebe medições de potência, tensão, frequência e estado de carga da bateria (SOC), e envia referências operacionais aos conversores.

Este manual não substitui estudos elétricos, instruções do fabricante, normas técnicas, procedimentos da concessionária ou avaliação de profissionais habilitados. Os valores numéricos apresentados são hipóteses didáticas deste exemplo e não devem ser aplicados diretamente a uma instalação real.

## 2. Variáveis e definições

- **SOC (State of Charge):** estimativa percentual da energia armazenada na bateria em relação à sua capacidade utilizável.
- **P_FV:** potência ativa instantânea produzida pelo sistema fotovoltaico.
- **P_BESS:** potência ativa do BESS no ponto de conexão com o barramento. Neste manual, P_BESS positiva representa descarga para o barramento; P_BESS negativa representa carregamento.
- **P_CARGA:** potência ativa consumida pelas cargas conectadas à microrrede.
- **P_REDE:** potência ativa importada da rede. Valor positivo representa importação; valor negativo representa exportação.
- **Modo conectado:** microrrede eletricamente conectada à rede da concessionária.
- **Modo ilhado:** microrrede desconectada da rede e alimentada pelos recursos locais.
- **Reserva operacional:** parcela de energia mantida no BESS para atender contingências ou necessidades futuras.

Desprezando perdas, a relação de balanço de potência ativa no modo conectado é:

\[
P_{REDE}=P_{CARGA}-P_{FV}-P_{BESS}.
\]

Assim, P_REDE positiva indica déficit de geração local em relação à carga, enquanto P_REDE negativa indica excedente local. O balanço é uma aproximação didática e não representa transitórios nem perdas elétricas.

## 3. Faixas operacionais do BESS

Para este exemplo, são adotados os seguintes limites de SOC:

| Condição | Faixa de SOC | Orientação |
|---|---:|---|
| Reserva inferior | SOC = 20% | Não programar descarga adicional abaixo deste limite. |
| Faixa preferencial | 20% a 90% | Operar normalmente, respeitando limites de potência e temperatura definidos pelo fabricante. |
| Limite superior | SOC = 90% | Não programar carregamento adicional acima deste limite. |

A faixa preferencial não significa que qualquer potência seja permitida. Os limites instantâneos de corrente, potência, tensão e temperatura devem ser respeitados conforme os dados do fabricante. Este manual não fornece valores para esses limites.

A lógica supervisória deve bloquear uma referência de descarga que leve o SOC abaixo de 20% e bloquear uma referência de carga que leve o SOC acima de 90%. Quando o SOC atingir um dos limites, o controlador deve reduzir a referência correspondente para zero ou para um valor compatível com a permanência dentro da faixa permitida.

## 4. Estratégia de despacho no modo conectado

No modo conectado, a rede da concessionária participa do balanço de potência. A estratégia didática prioriza o aproveitamento local da geração fotovoltaica e a preservação da reserva do BESS.

1. Quando P_FV for superior a P_CARGA e o SOC estiver abaixo de 90%, o excedente pode ser direcionado ao carregamento do BESS, respeitando os limites do conversor e da bateria.
2. Quando P_FV for inferior a P_CARGA, o BESS pode descarregar para reduzir a importação da rede, desde que o SOC permaneça igual ou superior a 20%.
3. Se o SOC atingir 20%, a descarga programada deve ser bloqueada. O déficit remanescente será suprido pela rede, se ela estiver disponível.
4. Se o SOC atingir 90%, o carregamento programado deve ser bloqueado. O excedente fotovoltaico poderá ser exportado, se a conexão e os ajustes autorizarem, ou limitado pelo controle de geração.
5. A prioridade entre redução de importação, exportação e reserva de energia deve ser definida pelo operador responsável. Este manual não estabelece tarifas, preços de energia ou regras de mercado.

**Exemplo didático A:** P_FV = 80 kW, P_CARGA = 50 kW e SOC = 60%. O excedente instantâneo é 30 kW antes das perdas. O BESS pode absorver parte ou todo esse excedente, desde que haja capacidade de carga e os limites do equipamento sejam respeitados. O manual não permite concluir que o BESS necessariamente carregará a 30 kW.

**Exemplo didático B:** P_FV = 20 kW, P_CARGA = 65 kW e SOC = 55%. O déficit local é 45 kW antes das perdas. O BESS pode contribuir com descarga para reduzir a importação, respeitando os limites de potência e o SOC mínimo. Não é possível determinar a potência efetiva de descarga sem os limites do equipamento e a referência do controlador.

## 5. Operação no modo ilhado

No modo ilhado, a conexão com a rede da concessionária está aberta. A geração local e o BESS devem atender às cargas dentro de suas capacidades. A continuidade do atendimento depende do equilíbrio instantâneo entre geração, armazenamento e demanda.

O controlador supervisório deve verificar a disponibilidade do BESS e da geração FV antes de autorizar a conexão de cargas adicionais. Se a potência disponível for insuficiente, o operador deve priorizar cargas conforme um plano de criticidade previamente aprovado. Este manual não define quais cargas são críticas nem a sequência de desligamento.

O BESS deve permanecer dentro da faixa de SOC definida na Seção 3. Ao atingir o limite inferior de 20%, a descarga adicional deve ser bloqueada. Se não houver geração suficiente para atender às cargas, poderá ser necessário reduzir ou desconectar cargas; o manual não especifica um esquema automático de alívio.

O retorno ao modo conectado somente deve ocorrer após confirmação de que a rede está disponível e de que a sincronização e as condições de conexão foram verificadas pelos dispositivos e procedimentos apropriados. Este documento não define limites de tensão, frequência, ângulo de fase, tempo de reconexão ou ajustes de proteção.

## 6. Alarmes e resposta operacional

O supervisório deve sinalizar, no mínimo, as seguintes condições:

- **SOC baixo:** SOC igual ou inferior a 20%. Ação: bloquear descarga programada e informar o operador.
- **SOC alto:** SOC igual ou superior a 90%. Ação: bloquear carga programada e informar o operador.
- **Perda de comunicação com o BESS:** ausência de atualização válida das medições ou estados. Ação: suspender novas referências de potência ao BESS e solicitar verificação pelo operador.
- **Medição inconsistente:** valor ausente, inválido ou fora da faixa de plausibilidade configurada. Ação: não utilizar o sinal inconsistente para calcular novas referências e solicitar inspeção.
- **Indisponibilidade da rede:** indicação de abertura do ponto de conexão ou condição de rede indisponível. Ação: confirmar o estado da microrrede e aplicar o procedimento de operação ilhada.

O manual não estabelece tempos de atuação, limites de plausibilidade numéricos, códigos de falha ou procedimentos de manutenção. Esses dados devem ser obtidos de documentação específica e não podem ser inferidos a partir deste texto.

## 7. Restrições e informações não especificadas

Este documento não informa: fabricante ou química da bateria; capacidade nominal em kWh; potência nominal do BESS; eficiência de carga ou descarga; limites térmicos; estratégia de controle de tensão e frequência; ajustes de proteção; requisitos de aterramento; limites de exportação; tarifas; custos; dimensionamento de cabos; parâmetros de filtros; nem requisitos regulatórios de uma jurisdição específica.

Quando uma pergunta depender de qualquer informação não especificada, a resposta correta do assistente é declarar que o manual não contém informação suficiente. O assistente não deve completar lacunas com conhecimento geral, suposições, valores típicos ou fontes externas.