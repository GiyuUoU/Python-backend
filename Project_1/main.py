from fastapi import FastAPI , HTTPException , Path , Query 
import json 

#Book Inventory and Discovery API

app = FastAPI(title="Book Inventory and Discovery API", 
              description="An API for managing and discovering books in an inventory.", 
              version="1.0.0")

# Helper function to load books from the JSON file
def load_books():
    with open("books.json","r") as f:
        return json.load(f)

#1. -> / endpoint is DONE
@app.get("/")
def home():
    return {
        "message": "Welcome to the Book Inventory and Discovery API!",
        "status": "running"
        }

#2. -> /books endpoint is DONE 
@app.get("/books")
def get_books():
    return load_books()

#4. -> /books/search endpoint is DONE
@app.get("/books/search")
def search_books(title: str = Query(None, description="Title of the book to search for"),
                 author : str = Query(None, description="Author name to filter by"),
                 min_price : int = Query(None, description="Minimum price of the book"),
                 max_price : int = Query(None, description="Maximum price of the book")
                ):
    
    data = load_books()
    filtered_data = []

    for book in data:
        if title and title.lower() not in book["title"].lower():
            continue
        if author and author.lower() not in book["author"].lower():
            continue
        if min_price is not None and book["price"] < min_price:
            continue
        if max_price is not None and book["price"] > max_price:
            continue
        filtered_data.append(book)

    return filtered_data

#6. -> /books/sort endpoint is DONE 
@app.get("/books/sort")
def sort_books(sort_by: str = Query(..., description="Field to sort by (title, author, price)"),
               order: str = Query("asc", description="Sort order (asc or desc)")):
    data = load_books()
    filtered_data = []

    if sort_by not in ["title", "author", "price"]:
        raise HTTPException(status_code=400, detail="Invalid sort field. Must be 'title', 'author', or 'price'.")
    else:
        filtered_data = sorted(data, key=lambda x: x[sort_by], reverse=(order == "desc"))

    return filtered_data

#7. -> /books/paginate endpoint
@app.get("/books/paginate")
def paginate_books(limit: int = Query(5, gt=0, description="Number of books to return per page"),
                   offset: int = Query(0, ge=0, description="Number of books to skip")):
    data = load_books()
    paginated_data = data[offset:   offset + limit]
    return paginated_data

#3. -> /books/{book_id} endpoint is DONE
@app.get("/books/{book_id}")
def get_book(book_id: int = Path(..., description="The ID of the book to retrieve")):
    data = load_books()
    filtered_data = []

    for book in data:
        if book["id"] == book_id:
            filtered_data.append(book)
    
    if filtered_data:
        return filtered_data[0]
    else:
        raise HTTPException(status_code=404, detail="Book not found")

#5. -> /books/category/{category} endpoint is DONE
@app.get("/books/category/{category}")
def get_books_by_category(category: str = Path(...)):
    data = load_books()
    filtered_data = []

    for book in data:
        if book["category"].lower() == category.lower():
            filtered_data.append(book)

    if filtered_data:
        return filtered_data
    else:
        raise HTTPException(status_code=404, detail="No books found in this category")
