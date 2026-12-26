function addCategory(link) {
  openCreateForm(link);
}
function addTag(link) {
  openCreateForm(link);
}

function openCreateForm(link) {
  let url = link.dataset.url;
  let select = link.closest(".fieldWrapper").querySelector("select");

  fetch(url, { headers: { "X-Requested-With": "XMLHttpRequest" } })
    .then((r) => r.text())
    .then((html) => {
      let dialog = document.createElement("dialog");
      dialog.innerHTML = html; // the actual Django-rendered form
      document.body.append(dialog);
      dialog.showModal();
      bindCreateForm(dialog, url, select);
    });
}

function bindCreateForm(dialog, url, select) {
  let form = dialog.querySelector("form");

  form.onsubmit = (e) => {
    e.preventDefault();

    fetch(url, {
      method: "POST",
      headers: { "X-Requested-With": "XMLHttpRequest" },
      body: new FormData(form), // ← all Django form fields + CSRF
    })
      .then((r) =>
        r.headers.get("content-type").includes("json")
          ? r.json().then((data) => ({ data }))
          : r.text().then((html) => ({ html })),
      )
      .then((res) => {
        if (res.html) {
          // invalid → re-rendered form with errors
          dialog.innerHTML = res.html;
          bindCreateForm(dialog, url, select);
          return;
        }

        let opt =
          select.querySelector(`option[value="${res.data.pk}"]`) ||
          new Option(res.data.name, res.data.pk);
        if (!opt.parentNode) select.add(opt);
        if (select.multiple) opt.selected = true;
        else select.value = res.data.pk;

        dialog.remove();
      })
      .catch((err) => console.log(`Error: ${err}`));
  };
}
