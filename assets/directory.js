document.addEventListener("DOMContentLoaded", () => {
  const isLog = window.location.pathname.startsWith("/logs/");
  const isArticle = isLog || window.location.pathname.startsWith("/posts/");
  if (!isArticle) return;
  const header = document.getElementById("title-block-header");
  if (!header) return;
  const slug = window.location.pathname.split("/")[2];
  if (!slug) return;
  const breadcrumb = document.createElement("nav");
  breadcrumb.className = "article-path";
  breadcrumb.setAttribute("aria-label", "文章路径");
  const home = document.createElement("a");
  home.href = "/";
  home.textContent = "~/notes";
  const blog = document.createElement("a");
  blog.href = isLog ? "/log.html" : "/blog.html";
  blog.textContent = isLog ? "log" : "blog";
  const current = document.createElement("span");
  current.textContent = decodeURIComponent(slug) + "/";
  current.setAttribute("aria-current", "page");
  breadcrumb.append(home, document.createTextNode(" / "), blog,
    document.createTextNode(" / "), current);
  header.prepend(breadcrumb);
  const blogLink = document.querySelector(isLog ? '.navbar a[href$="log.html"]' : '.navbar a[href$="blog.html"]');
  if (blogLink) {
    blogLink.classList.add("active");
    blogLink.setAttribute("aria-current", "location");
  }
});

// Warm only the destination the reader is pointing at.
if (!navigator.connection?.saveData && !/2g/.test(navigator.connection?.effectiveType || '')) {
  const seen = new Set();
  const warm = event => {
    const link = event.target.closest?.('.navbar a[href], .article-path a[href]');
    if (!link || link.origin !== location.origin || link.pathname === location.pathname ||
        seen.has(link.href) || !/\.html$|\/$/.test(link.pathname)) return;
    seen.add(link.href);
    const hint = document.createElement('link');
    hint.rel = 'prefetch';
    hint.href = link.href;
    document.head.append(hint);
  };
  document.addEventListener('pointerover', warm, {passive:true});
  document.addEventListener('focusin', warm);
}
