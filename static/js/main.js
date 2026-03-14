function searchTask() {

    let input = document.getElementById("taskSearch").value.toLowerCase();
    let rows = document.querySelectorAll(".task-row");

    let resultBox = document.getElementById("searchResults");
    let resultList = document.getElementById("searchResultsList");

    resultList.innerHTML = "";

    if (input === "") {
        resultBox.style.display = "none";
        return;
    }

    rows.forEach(function(row) {

        let heading = row.querySelector(".task-heading").textContent;
        let desc = row.querySelector(".task-desc").textContent;

        if (heading.toLowerCase().includes(input) || desc.toLowerCase().includes(input)) {

            let item = document.createElement("div");

            item.className = "list-group-item";

            item.innerHTML =
                "<strong>" + heading + "</strong><br><small>" + desc + "</small>";

            resultList.appendChild(item);

        }

    });

    if (resultList.innerHTML === "") {
        resultList.innerHTML = "<div class='list-group-item text-muted'>No tasks found</div>";
    }

    resultBox.style.display = "block";
}


function closeSearch() {

    document.getElementById("searchResults").style.display = "none";
    document.getElementById("taskSearch").value = "";

}