function showMore() {
  let pageCur = Number(document.getElementById("page-cur").value);

  pageCur += 1;

  fetch(`?page=${pageCur}`, {
    headers: {
      "X-Requested-With": "XMLHttpRequest",
    },
  })
    .then((response) => {
      console.log(response);
      if (!response.ok) {
        throw new Error(`Network response was not ok: ${response.statusText}`);
      }
      return response.text();
    })
    .then((data) => {
      document.getElementsByClassName("articles-container")[0].innerHTML += data;
      document.getElementById("page-cur").value = pageCur;
    })
    .catch((error) => console.log(`Error: ${error}`));
}
