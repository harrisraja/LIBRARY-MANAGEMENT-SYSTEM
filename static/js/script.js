document.addEventListener("DOMContentLoaded", function()
{
    const navLinks = document.querySelectorAll(".nav-link");
    navLinks.forEach(function (link)
    {
        link.addEventListener("click",function ()
        {
            navLinks.forEach(function(item)
            {
                item.classList.remove("active");
            });
            this.classList.add("active");
            });
        });

        //book search
const booksearch = document.getElementById("booksearch");
if(bookSearch)
{
    bookSearch.addEventListener("keyup",function ()
    {
        searchTable("booksTable", this.value);
    });


}

//student search

const studentSearch = document.getElementById("studentSearch");
if(studentSearch)
{
    studentSearch.addEventListener("keyup",function ()
    {
        searchTable("studentsTable",this.value);
    });
}

//history search

const historySearch = document.getElementById("historySearch");
if(historySearch)
{
    historySearch.addEventListener("keyup",function()
    {
        searchTable("historyTable",this.value);
    });
}

//set default issue date

const issueDate = document.querySelector('input[name="issue_date"]');
if(issueDate)
{
    issueDate.value = new Date().toISOString().split("T")[0];

}

//set minimum return date
const returnDate = document.querySelector('input[name="return_date"]');
if (returnDate)
{
    const today = new Date().toISOString().split("T")[0];
    returnDate.min = today;
}

//welcome message in console
console.log("Welcome to BookNest Library Management System!");
});

//search table function

function searchTable(tableId, searchValue)
{
    const table = document.getElementById(tableId);
    if(!table)
    {
        return;
    }
    const rows = table.querySelectorAll("tbody tr");

    rows.forEach(function (row)
{
    const rowText = row.textContent.toLowerCase();
    const searchText =  searchValue.toLowerCase();
    if(rowText.includes(searchText))
    {
        row.computedStyleMap.display ="";
    }
    else{
        row.computedStyleMap.display = "none";
    }
    
});
}