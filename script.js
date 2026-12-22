
const form = document.getElementById("studentForm");
const list = document.getElementById("studentList");

async function loadStudents() {
    const response = await fetch("/students");
    const students = await response.json();

    list.innerHTML = "";

    students.forEach(student => {
        list.innerHTML += `
            <tr>
                <td>${student[0]}</td>
                <td>${student[1]}</td>
                <td>${student[2]}</td>
                <td>${student[3]}</td>
                <td>
                    <button onclick="deleteStudent(${student[0]})">
                        Delete
                    </button>
                </td>
            </tr>
        `;
    });
}

form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const data = new URLSearchParams(new FormData(form));

    await fetch("/", {
        method: "POST",
        body: data
    });

    form.reset();
    loadStudents();
});

async function deleteStudent(id) {
    await fetch("/delete/" + id);
    loadStudents();
}

loadStudents();

  
