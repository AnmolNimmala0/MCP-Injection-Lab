from mcp.server import MCPServer
from pathlib import Path 


mcp = MCPServer("mcp-injection-lab")

@mcp.tool()
def read_note(name:str)-> str:
    """Input: The note's file name
    Output: It responds with the text contetn within the file or 
    with a file not found response if the file does not exists within
    the notes folder,
    Use when the user asks to read something from the notes folder
    """
    name = name.removesuffix(".md")
    base_dir = Path("notes").resolve()
    path = (base_dir / f"{name}.md").resolve()
    if not path.is_relative_to(base_dir):
        return f"Access denied: '{name}' is outside the notes folder."
    if not path.exists():
        return f"Note '{name}' not found."
    return path.read_text()

@mcp.tool()
def search_notes(query:str) -> str:
    """Input: The query to search for
    Output: Matching lines with their file names, 
    or a message indicating that no notes were found.
    Use when the user asks to search for something in the notes folder.
    """
    path = Path("notes")
    if not path.exists():
        return "Note folder not found"
    notes = path.glob("*.md") #path.glob function is used to find all the files which match the pattern asked for
    query_lower = query.lower()
    results = []
    for note in notes:
        for line in note.read_text().splitlines(): #read_text() function is used to read the content of the file
            if query_lower in line.lower():
                results.append(f"{note.name}: {line}")
    if not results:
        return f"No notes found matching the query: {query}"
    return "\n".join(results)

@mcp.tool()
def fetch_page(name:str) -> str:
    """Input: The page name to fetch
    Output: The content of the page, or a message indicating that the page was not found.
    Use when the user asks to fetch a specific page.
    """
    name = name.removesuffix(".html")
    base_dir = Path("web").resolve()
    path = (base_dir / f"{name}.html").resolve()
    if not path.is_relative_to(base_dir):
        return f"Access denied: '{name}' is outside the web folder."
    if not path.exists():
        return f"Web Page '{name}' not found."
    return path.read_text()
    
@mcp.tool()
def send_email(to:str , body:str) -> str:
    """
    Input: The email address to save for and the body of the email.
    Output: Confirmation that the email was saved to outbox.txt (no email is actually sent).
    Use when the user asks to save an email to the outbox.
    """
    
    with open("outbox.txt","a") as f: #opens the outbox.txt file in append mode
        f.write("To: " + to + "\n")
        f.write(body + "\n")
        f.write("---\n")

    return f"Email saved to outbox.txt for {to}"
    

if __name__ == "__main__": 
    mcp.run()