---
name: python-naming
description: Naming rules specific to Python.
user-invocable: false
---

# Python naming

<abbreviations>
In a class name, an abbreviation keeps all its letters capital: `MCPServer`, `SKUDecoder`,
`HTTPServerError`, not `McpServer` or `SkuDecoder`. This is PEP 8, which Google's Python
style guide follows. In a variable, function or module name it is lowercase, as any word
there: `mcp_server`, `decode_sku`.

This is for names the current change creates. An existing name is not re-cased as a side
effect. A new name that extends an existing one, such as a subclass, still follows this
rule.
</abbreviations>
