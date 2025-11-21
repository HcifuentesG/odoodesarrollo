document.addEventListener('DOMContentLoaded', function () {
  var links = Array.prototype.slice.call(document.querySelectorAll('a[href]'));
  links.forEach(function (a) {
    var href = a.getAttribute('href');
    if (!href) return;
    var isDoc = /\.(pdf|docx?|xlsx?|xls)(\?|$)/i.test(href);
    var isModuleAttachment = href.indexOf('/invima_website/static/attachments/') !== -1;
    if (!(isDoc || isModuleAttachment)) return;
    try {
      var url = new URL(href, window.location.origin);
      var parts = url.pathname.split('/');
      if (parts.length > 0) {
        var last = parts.pop();
        var safe = encodeURIComponent(decodeURIComponent(last));
        parts.push(safe);
        url.pathname = parts.join('/');
        a.setAttribute('href', url.toString());
      }
    } catch (e) {}
    a.setAttribute('target', '_blank');
    a.setAttribute('rel', 'noopener');
  });
});