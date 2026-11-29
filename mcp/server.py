"""Expose pinned catalogue records through read-only MCP resources over stdio."""
from mcp.server.fastmcp import FastMCP

from catalogue import load, lookup, read, validate

catalogue = load()
errors = validate(catalogue)
if errors:
    raise ValueError("\n".join(errors))

manifest = read("mcp/catalogue.json")
base = manifest["resource_base"]
server = FastMCP("Accessible Chatbots catalogue")


@server.resource(base + "/manifest", mime_type="application/json")
def manifest_resource() -> dict:
    """List the available catalogue sections."""
    return manifest


def register_service(service):
    def service_resource() -> list | dict:
        return catalogue[service]

    server.resource(base + "/" + service, name=service, mime_type="application/json")(service_resource)


for service in manifest["services"]:
    register_service(service)


@server.resource(base + "/object/{identifier}", mime_type="application/json")
def object_resource(identifier: str) -> dict:
    """Retrieve precisely one record by its published ID."""
    return lookup(catalogue, identifier)


if __name__ == "__main__":
    server.run(transport="stdio")
