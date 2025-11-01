document.getElementById('uploadForm').addEventListener('submit', function(e){
    e.preventDefault();
    let fileInput = document.getElementById('fileInput');
    let file = fileInput.files[0];
    let formData = new FormData();
    formData.append('file', file);

    fetch('/upload', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById('summaryText').innerText = data.summary;
    })
    .catch(err => {
        console.error(err);
        alert('Error uploading file');
    });
});
