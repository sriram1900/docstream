def test_upload_and_retrieve_document(client, tmp_path):

    pdf_content = b"%PDF-1.4\nDocStream test document"

    # Upload a PDF.
    upload_response = client.post(
        "/upload",
        files={
            "file": (
                "resume.pdf",
                pdf_content,
                "application/pdf"
            )
        }
    )

    assert upload_response.status_code == 201

    data = upload_response.json()

    assert data["filename"] == "resume.pdf"
    assert data["size_bytes"] == len(pdf_content)
    assert data["status"] == "STORED"

    document_id = data["document_id"]

    # Verify that the physical file exists.
    stored_file = tmp_path / f"{document_id}.pdf"
    assert stored_file.exists()

    # Retrieve the same document using its UUID.
    get_response = client.get(f"/documents/{document_id}")

    assert get_response.status_code == 200
    assert get_response.json()["document_id"] == document_id
    assert get_response.json()["filename"] == "resume.pdf"


def test_reject_invalid_pdf(client):
    response = client.post(
        "/upload",
        files={
            "file": (
                "notes.txt",
                b"This is not a PDF",
                "text/plain"
            )
        }
    )

    assert response.status_code == 400


def test_document_not_found(client):
    response = client.get(
        "/documents/00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code == 404


def test_invalid_document_uuid(client):
    response = client.get("/documents/not-a-uuid")

    assert response.status_code == 422