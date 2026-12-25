import pytest
from pydantic import BaseModel
from clients.files.files_client import get_files_client, FilesClient
from fixtures.users import UserFixture
from clients.files.files_schema import CreateFileRequestSchema, CreateFileResponseSchema

class FileFixture(BaseModel):
    request: CreateFileRequestSchema
    response: CreateFileResponseSchema

@pytest.fixture
def files_client(function_user: UserFixture) -> FilesClient:
    return get_files_client(function_user.authentication_user)

@pytest.fixture
def function_files(files_client: FilesClient) -> FileFixture:
    request = CreateFileRequestSchema(upload_file="./testdata/files/Cindy.jpeg")
    response = files_client.create_file(request)
    return FileFixture(request=request, response=response)