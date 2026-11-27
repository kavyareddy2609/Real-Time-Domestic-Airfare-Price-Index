
document.getElementById("searchBtn").addEventListener("click", function () {

    const source = document.getElementById("source").value.trim();
    const destination = document.getElementById("destination").value.trim();
    const date = document.getElementById("date").value;

    if (source === "" || destination === "" || date === "") {
        alert("Please enter the source, destination and departure date.");
        return;
    }

    if (source.toLowerCase() === destination.toLowerCase()) {
        alert("Source and destination cannot be the same.");
        return;
    }

    document.getElementById("chart").innerText =
        "Search selected: " + source + " to " + destination +
        " on " + date + ". Flight data integration is coming next.";

});
