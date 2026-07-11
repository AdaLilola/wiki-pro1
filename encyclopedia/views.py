# #decide what happens when user writes anything in the search bar like redirect usw.

from django.shortcuts import render, redirect
import random
import markdown

from . import util


def convert_markdown_to_html(title):       # check markdown of entry that exists
    content = util.get_entry(title)
    if content is None:                  #if the file doesn't exist, there's no md files to convert
        return None

    markdowner = markdown.Markdown()
    return markdowner.convert(content)


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })


def entry(request, title):
    html_content = convert_markdown_to_html(title)

    if html_content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "404 No entry found"
        })

    return render(request, "encyclopedia/entry.html", {
    "content": html_content,
    "title": title
    })


def search(request):
    query = request.GET.get("q", "").strip()
    entries = util.list_entries()

    if not query:
        return render(request, "encyclopedia/search.html", {
            "query": query,
            "results": []
        })

    for e in entries:
        if query.lower() == e.lower():
            return redirect("entry", title=e)

    results = [e for e in entries if query.lower() in e.lower()]

    return render(request, "encyclopedia/search.html", {
        "query": query,
        "results": results
    })


def create(request):
    if request.method == "POST":
        title = request.POST.get("title").strip().capitalize()
        content = request.POST.get("content")

        content = f"# {title}\n\n{content}"
    
        for e in util.list_entries():
            if title.lower() == e.lower():
                return render(request, "encyclopedia/createp.html", {
                    "error": "Entry already exists"
                })

        util.save_entry(title, content)
        return redirect("entry", title)

    return render(request, "encyclopedia/createp.html")


def edit(request, title):
    if request.method == "POST":
        content = request.POST.get("content")
        util.save_entry(title, content)
        return redirect("entry", title=title)

    content = util.get_entry(title)

    return render(request, "encyclopedia/editp.html", {
        "title": title,
        "content": content
    })


def random_page(request):
    entries = util.list_entries()
    if not entries:
        return redirect("index")

    choice = random.choice(entries)
    return redirect("entry", title=choice)
