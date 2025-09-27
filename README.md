https://medium.com/@suganthi2496/fastapi-crud-operations-simplified-from-setup-to-implementation-c2d0b3449199

https://www.bing.com/videos/riverview/relatedvideo?&q=python+uv+tutorial&&mid=57AF501AC935512F276E57AF501AC935512F276E&&FORM=VRDGAR

1. PIP Install UV
2. UV init crudapi_swaggerdoc
3. cd crudapi_swaggerdoc
4. uv add fastapi uvicon
5. To run the application: uvicorn main:app -- reload --port 8080
6. Uses Pydantic Model: It is a library that uses annotations to validate data and manage configuration.
- it enforces type limits at runtime 
- Provides user friendly errors when data are not valid.
- Convert complex data types to Json (Serilization).
- Managesconfiguration with support for environmental variable.
- Supports customs validation logic
CRUD
In-Memory is used to replace real database. A pyhton list is used. List = []

This is a boiler plate design to teach newby on fast api with python.