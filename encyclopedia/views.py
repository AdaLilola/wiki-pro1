#decide what happens when user writes anything in the search bar like redirect usw.

from django.shortcuts import render,redirect

from . import util
import markdown,random


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, title):
    content = util.get_entry(title)
    if content is None:
        # raise Http404("Entry does not exist") # Triggers 404.html
        # return render(request, 'template.html', {'item': item})
        return render(request, "encyclopedia/error.html",{
            "message":"404 No entry found"
        })
    else:
        # convert markdown to HTML
        html_content = markdown.markdown(content)
        return render(request, "encyclopedia/entry.html",{
            "title": title,
            "content": html_content
        })

def search(request):
    query = request.GET.get("q")
    entries = util.list_entries()

    # exact match → redirect
    for entry in entries:
        if query.lower() == entry.lower():
            return redirect("entry", query)

    # partial matches
    results = [e for e in entries if query.lower() in e.lower()]

    return render(request, "encyclopedia/search.html", {
        "query": query,
        "results": results
    })
    
def create(request):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")

        entries = util.list_entries()

        # if already exists → error
        for entry in entries:
            if title.lower() == entry.lower():
                return render(request, "encyclopedia/createp.html", {
                    "error": "Entry already exists"
                })


        # save new entry
        util.save_entry(title, content)

        # redirect to new page
        return redirect("entry", title)

    return render(request, "encyclopedia/createp.html")
    

def edit(request, title):
    print("METHOD:", request.method)


    if request.method == "POST":
        content = request.POST.get("content")

        # overwrite existing file
        util.save_entry(title, content)

        return redirect("entry", title)

    # GET request → load existing content
    content = util.get_entry(title)

    return render(request, "encyclopedia/editp.html", {
        "title": title,
        "content": content
    })

def random_page(request):
    entries = util.list_entries()
    choice = random.choice(entries)
    return redirect("entry", title=choice)

# def delete_entry(request, title):
#     util.delete_entry(title) 
#     return redirect("index")