# Portfólio MASS — V3

## Alterações aplicadas

- Logo compacta no cabeçalho, sem o subtítulo ilegível em tamanhos pequenos.
- Texto “Sobre mim” reposicionado para destacar atuação profissional antes da formação.
- Bloco de perfil redesenhado e preparado para receber uma foto profissional.
- Indicadores do hero reescritos com contexto e valor de negócio.
- Nova seção de resultados e capacidade técnica.
- Três estudos de caso interativos com problema, solução, arquitetura e resultado.
- Contato profissional atualizado para `marcosaredessantos@gmail.com`.
- Botão direto para WhatsApp: `(31) 98734-2772`.
- Experiência descrita com Inteligência Comercial, vendas, dashboards, ERP/CRM e automações.
- Tipografia futurista limitada às chamadas principais; textos e cards usam Inter.
- Melhorias de foco, teclado, responsividade e navegação dos modais.

## Foto profissional

O bloco “MA — Marcos Aredes” funciona como alternativa visual sem imagem. Para usar uma foto:

1. Salve a imagem em `_img/perfil-marcos.webp`.
2. Substitua o conteúdo de `.perfil_badge` no `index.html` por:

```html
<img class="foto_perfil" src="_img/perfil-marcos.webp" alt="Foto profissional de Marcos Aredes">
```

3. Acrescente ao CSS:

```css
.foto_perfil {
  width: 100%;
  height: 100%;
  min-height: 240px;
  object-fit: cover;
  border-radius: 22px;
}
```

## Formulário

O formulário usa FormSubmit. No primeiro envio, será necessário confirmar o endereço de e-mail para ativar o recebimento.
