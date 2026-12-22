from urllib.parse import quote

from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.template.loader import render_to_string
from django.utils import timezone
from django.views.decorators.http import require_GET

from .content import BOOKING_STEPS, GALLERY_ITEMS, SERVICE_BY_KEY, SERVICES
from .forms import ContactForm
from .models import BlogPost, Page


WHATSAPP_NUMBER = "919911256384"


def site_context(**extra):
    return {"whatsapp_number": WHATSAPP_NUMBER, "services_nav": SERVICES, **extra}


def home(request):
    return render(
        request,
        "studio/home.html",
        site_context(services=SERVICES, booking_steps=BOOKING_STEPS, today=timezone.localdate()),
    )


def about(request):
    return render(request, "studio/about.html", site_context(booking_steps=BOOKING_STEPS))


def services(request):
    return render(request, "studio/services.html", site_context(services=SERVICES))


def gallery(request):
    active = request.GET.get("filter", "all")
    if active != "all" and active not in SERVICE_BY_KEY:
        active = "all"
    categories = {item["category"] for item in GALLERY_ITEMS}
    filters = [s for s in SERVICES if s["key"] in categories]
    return render(
        request,
        "studio/gallery.html",
        site_context(gallery_items=GALLERY_ITEMS, gallery_filters=filters, active_filter=active),
    )


def _whatsapp_enquiry_url(data):
    occasion = SERVICE_BY_KEY[data["occasion"]]["title"]
    lines = [
        "Hello Sanju Digital Studio, I would like to check availability.",
        f"Name: {data['name']}",
        f"Phone: {data['phone']}",
        f"Occasion: {occasion}",
    ]
    if data.get("event_date"):
        lines.append(f"Date: {data['event_date']:%d %b %Y}")
    if data.get("location"):
        lines.append(f"Venue/area: {data['location']}")
    lines.append(f"Details: {data['message']}")
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(chr(10).join(lines))}"


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            # The site has no mail/database backend in production, so hand the
            # validated enquiry to WhatsApp, prefilled, for the visitor to send.
            return redirect(_whatsapp_enquiry_url(form.cleaned_data))
    else:
        initial = {}
        if request.GET.get("occasion") in SERVICE_BY_KEY:
            initial["occasion"] = request.GET["occasion"]
        for field in ("event_date", "location"):
            if request.GET.get(field):
                initial[field] = request.GET[field][:120]
        form = ContactForm(initial=initial)
    return render(request, "studio/contact.html", site_context(form=form, booking_steps=BOOKING_STEPS))


def blog_list(request):
    posts = BlogPost.objects.filter(is_published=True, published_at__lte=timezone.now()).select_related("author").prefetch_related("categories")
    return render(request, "studio/blog_list.html", site_context(posts=posts))


def blog_detail(request, slug):
    post = get_object_or_404(
        BlogPost.objects.filter(is_published=True, published_at__lte=timezone.now())
        .select_related("author")
        .prefetch_related("categories", "tags", "related_posts"),
        slug=slug,
    )
    return render(request, "studio/blog_detail.html", site_context(post=post))


def page_detail(request, slug):
    page = get_object_or_404(Page, slug=slug, is_published=True)
    return render(request, "studio/page_detail.html", site_context(page=page))


@require_GET
def robots_txt(request):
    content = "User-agent: *\nAllow: /\nDisallow: /admin/\nSitemap: https://sanjudigitalstudio.com/sitemap.xml\n"
    return HttpResponse(content, content_type="text/plain")


@require_GET
def sitemap_xml(request):
    pages = Page.objects.filter(is_published=True)
    posts = BlogPost.objects.filter(is_published=True, published_at__lte=timezone.now())
    xml = render_to_string("studio/sitemap.xml", {"pages": pages, "posts": posts, "request": request})
    return HttpResponse(xml, content_type="application/xml")
