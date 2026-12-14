"""Exercise public and private Azure Blob containers against local Azurite."""
from azure.core.exceptions import HttpResponseError, ResourceExistsError
from azure.storage.blob import BlobServiceClient, ContainerClient

ACCOUNT = "devstoreaccount1"
KEY = "Eby8vdM02xNOcqFlqUwJPLlmEtlCDXJ1OUzFT50uSRZ6IFsuFq2UVErCz4I6tq/K1SZFPTOtr/KBHBeksoGMGw=="
ENDPOINT = f"http://127.0.0.1:10000/{ACCOUNT}"
CONNECTION_STRING = (
    f"DefaultEndpointsProtocol=http;AccountName={ACCOUNT};AccountKey={KEY};"
    f"BlobEndpoint={ENDPOINT};"
)
OBJECT_NAME = "evidence.txt"
OBJECT_DATA = b"synthetic storage security practical\n"


def main():
    service = BlobServiceClient.from_connection_string(CONNECTION_STRING)
    for name, public_access in (("training-public", "container"), ("training-private", None)):
        try:
            service.create_container(name, public_access=public_access)
        except ResourceExistsError:
            pass
        print(f"create {name}: HTTP 201")
        service.get_blob_client(name, OBJECT_NAME).upload_blob(OBJECT_DATA, overwrite=True)
        print(f"upload {name}/{OBJECT_NAME}: HTTP 201")

    public = ContainerClient.from_container_url(f"{ENDPOINT}/training-public")
    names = [blob.name for blob in public.list_blobs()]
    print(f"anonymous public listing: HTTP 200 {names}")
    public_data = public.download_blob(OBJECT_NAME).readall()
    print(f"anonymous public blob read: HTTP 200 {public_data.decode().strip()}")

    private = ContainerClient.from_container_url(f"{ENDPOINT}/training-private")
    try:
        private.download_blob(OBJECT_NAME).readall()
        print("anonymous private blob read: HTTP 200 (unexpected)")
    except HttpResponseError as error:
        print(f"anonymous private blob read: HTTP {error.status_code}")


if __name__ == "__main__":
    main()
