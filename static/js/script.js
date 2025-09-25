function clearForm() {
    document.getElementById('supplierForm').reset();
    alert('Formulaire réinitialisé !');
}

function confirmDelete(name) {
    return confirm('Voulez-vous vraiment supprimer le fournisseur : ' + name + ' ?');
}