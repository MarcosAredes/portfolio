const abrir = document.getElementById("abrir_menu");
const fechar = document.getElementById("fechar_menu");
const menuMobile = document.getElementById("menu_mobile");
const overlay = document.getElementById("overlay_menu");
const linksMobile = menuMobile ? menuMobile.querySelectorAll("a") : [];

function abrirMenu() {
   menuMobile.classList.add("open_main");
   overlay.classList.add("open_main");
}

function fecharMenu() {
   menuMobile.classList.remove("open_main");
   overlay.classList.remove("open_main");
}

if (abrir && fechar && menuMobile && overlay) {
   abrir.addEventListener("click", abrirMenu);
   fechar.addEventListener("click", fecharMenu);
   overlay.addEventListener("click", fecharMenu);
   linksMobile.forEach((link) => link.addEventListener("click", fecharMenu));
}
