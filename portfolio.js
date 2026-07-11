const abrir = document.getElementById("abrir_menu");
const fechar = document.getElementById("fechar_menu");
const menuMobile = document.getElementById("menu_mobile");
const overlay = document.getElementById("overlay_menu");
const linksMobile = menuMobile ? menuMobile.querySelectorAll("a") : [];
let ultimoFoco = null;

function elementosFocaveis(container) {
  if (!container) return [];
  return [...container.querySelectorAll(
    'a[href], button:not([disabled]), input:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])'
  )];
}

function definirMenu(aberto) {
  if (!menuMobile || !overlay || !abrir) return;

  menuMobile.classList.toggle("open_main", aberto);
  overlay.classList.toggle("open_main", aberto);
  menuMobile.setAttribute("aria-hidden", String(!aberto));
  abrir.setAttribute("aria-expanded", String(aberto));
  document.body.classList.toggle("menu_aberto", aberto);
  menuMobile.inert = !aberto;

  if (aberto) {
    ultimoFoco = document.activeElement;
    (fechar || elementosFocaveis(menuMobile)[0])?.focus();
  } else if (ultimoFoco instanceof HTMLElement) {
    ultimoFoco.focus();
  }
}

if (menuMobile) menuMobile.inert = true;

abrir?.addEventListener("click", () => definirMenu(true));
fechar?.addEventListener("click", () => definirMenu(false));
overlay?.addEventListener("click", () => definirMenu(false));
linksMobile.forEach((link) => link.addEventListener("click", () => definirMenu(false)));

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") definirMenu(false);

  if (event.key === "Tab" && menuMobile?.classList.contains("open_main")) {
    const focaveis = elementosFocaveis(menuMobile);
    const primeiro = focaveis[0];
    const ultimo = focaveis[focaveis.length - 1];

    if (event.shiftKey && document.activeElement === primeiro) {
      event.preventDefault();
      ultimo?.focus();
    } else if (!event.shiftKey && document.activeElement === ultimo) {
      event.preventDefault();
      primeiro?.focus();
    }
  }
});

// Entrada suave dos blocos sem esconder conteúdo quando o JS estiver indisponível.
const reduzirMovimento = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const elementosReveal = document.querySelectorAll(".reveal");

if (!reduzirMovimento && "IntersectionObserver" in window) {
  document.body.classList.add("animacoes");
  const observerReveal = new IntersectionObserver(
    (entries, observer) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is_visible");
        observer.unobserve(entry.target);
      });
    },
    { threshold: 0.12, rootMargin: "0px 0px -45px" }
  );
  elementosReveal.forEach((elemento) => observerReveal.observe(elemento));
}

// Destaca no menu a seção que está sendo visualizada.
const secoes = document.querySelectorAll("main section[id]");
const linksNavegacao = document.querySelectorAll('.menu_desktop a[href^="#"]');

if ("IntersectionObserver" in window && secoes.length) {
  const observerSecao = new IntersectionObserver(
    (entries) => {
      const visivel = entries
        .filter((entry) => entry.isIntersecting)
        .sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];

      if (!visivel) return;
      linksNavegacao.forEach((link) => {
        const ativo = link.getAttribute("href") === `#${visivel.target.id}`;
        link.classList.toggle("ativo", ativo);
        if (ativo) link.setAttribute("aria-current", "location");
        else link.removeAttribute("aria-current");
      });
    },
    { threshold: [0.2, 0.45, 0.7], rootMargin: "-20% 0px -60%" }
  );
  secoes.forEach((secao) => observerSecao.observe(secao));
}

const anoAtual = document.getElementById("ano_atual");
if (anoAtual) anoAtual.textContent = String(new Date().getFullYear());

// Estudos de caso em modais acessíveis.
const botoesCase = document.querySelectorAll("[data-modal]");
const modaisCase = document.querySelectorAll(".case_modal");

botoesCase.forEach((botao) => {
  botao.addEventListener("click", () => {
    const modal = document.getElementById(botao.dataset.modal || "");
    if (!(modal instanceof HTMLDialogElement)) return;
    modal.showModal();
    modal.querySelector(".modal_close")?.focus();
  });
});

modaisCase.forEach((modal) => {
  modal.querySelector(".modal_close")?.addEventListener("click", () => modal.close());

  modal.addEventListener("click", (event) => {
    const rect = modal.getBoundingClientRect();
    const clicouFora =
      event.clientX < rect.left ||
      event.clientX > rect.right ||
      event.clientY < rect.top ||
      event.clientY > rect.bottom;
    if (clicouFora) modal.close();
  });
});
