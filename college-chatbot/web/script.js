function send() {
    let input = document.getElementById("userInput").value.toLowerCase();
    let response = "";

    if(input.includes("course")) {
        response = "We offer B.Tech, BCA, B.Sc, MBA";
    }
    else if(input.includes("admission")) {
        response = "Admissions start in June";
    }
    else if(input.includes("fee")) {
        response = "The annual fee is around 75000 INR";
    }
    else {
        response = "Sorry, I didn't understand your query";
    }

    document.getElementById("response").innerText = response;
}