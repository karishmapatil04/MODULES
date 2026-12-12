try {
    var n = Number("John");
    if (isNaN(n)) { throw "Please type a valid number!"; }
    console.log(100 / n);
} catch (err) {
    console.log("Error: " + err);
}